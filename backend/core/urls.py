from django.urls import path
from .views import (
    PostListAPIView,
    PostCommentsAPIView,
    LikePostAPIView,
    LikeCommentAPIView,
    LeaderboardAPIView
)

urlpatterns = [
    path('posts/', PostListAPIView.as_view()),
    path('posts/<int:post_id>/comments/', PostCommentsAPIView.as_view()),
    path('posts/<int:post_id>/like/', LikePostAPIView.as_view()),
    path('comments/<int:comment_id>/like/', LikeCommentAPIView.as_view()),
    path('leaderboard/', LeaderboardAPIView.as_view()),
]
