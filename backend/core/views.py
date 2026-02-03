from django.db import transaction, IntegrityError
from django.db.models import Count, Sum
from django.utils import timezone
from datetime import timedelta

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import (
    Post, Comment,
    PostLike, CommentLike,
    KarmaEvent
)
from .serializers import PostSerializer


# ---------- COMMENT TREE BUILDER ----------

def build_comment_tree(comments):
    comment_dict = {}
    roots = []

    for c in comments:
        comment_dict[c.id] = {
            'id': c.id,
            'author': {
                'id': c.author.id,
                'username': c.author.username
            },
            'content': c.content,
            'created_at': c.created_at,
            'replies': []
        }

    for c in comments:
        if c.parent_id:
            comment_dict[c.parent_id]['replies'].append(comment_dict[c.id])
        else:
            roots.append(comment_dict[c.id])

    return roots


# ---------- POSTS ----------

class PostListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        posts = (
            Post.objects
            .select_related('author')
            .annotate(like_count=Count('postlike'))
            .order_by('-created_at')
        )
        return Response(PostSerializer(posts, many=True).data)


# ---------- COMMENTS ----------

class PostCommentsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, post_id):
        comments = (
            Comment.objects
            .filter(post_id=post_id)
            .select_related('author')
            .order_by('created_at')
        )
        return Response(build_comment_tree(comments))


# ---------- LIKES + KARMA ----------

class LikePostAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, post_id):
        try:
            with transaction.atomic():
                PostLike.objects.create(user=request.user, post_id=post_id)
                KarmaEvent.objects.create(
                    user=request.user,
                    points=5,
                    source_type='post_like',
                    source_id=post_id
                )
        except IntegrityError:
            return Response({"detail": "Already liked"}, status=400)

        return Response({"detail": "Post liked"}, status=201)


class LikeCommentAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, comment_id):
        try:
            with transaction.atomic():
                CommentLike.objects.create(user=request.user, comment_id=comment_id)
                KarmaEvent.objects.create(
                    user=request.user,
                    points=1,
                    source_type='comment_like',
                    source_id=comment_id
                )
        except IntegrityError:
            return Response({"detail": "Already liked"}, status=400)

        return Response({"detail": "Comment liked"}, status=201)


# ---------- LEADERBOARD (LAST 24 HOURS) ----------

class LeaderboardAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        since = timezone.now() - timedelta(hours=24)

        leaderboard = (
            KarmaEvent.objects
            .filter(created_at__gte=since)
            .values('user__id', 'user__username')
            .annotate(total_karma=Sum('points'))
            .order_by('-total_karma')[:5]
        )

        return Response(leaderboard)
