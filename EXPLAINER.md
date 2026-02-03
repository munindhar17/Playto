Playto Engineering Challenge – Technical Explanation

This document explains the key technical decisions made while building the Community Feed prototype, with emphasis on data modeling, query efficiency, and correctness under concurrency.

1. The Tree — Threaded Comments Design
Database Modeling

Threaded comments are modeled using a self-referential foreign key:

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    parent = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        related_name="replies",
        on_delete=models.CASCADE
    )
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


Top-level comments have parent = NULL

Replies reference another Comment

This allows unlimited nesting depth (Reddit-style)

Avoiding the N+1 Query Problem

To avoid recursive database queries:

All comments for a post are fetched in a single query

Related user data is fetched using select_related

comments = (
    Comment.objects
    .filter(post_id=post_id)
    .select_related("author")
    .order_by("created_at")
)

Serializing the Comment Tree

The comment tree is constructed in memory, not via recursive database calls.

Algorithm:

Create a dictionary of all comments by ID

Attach each comment to its parent’s replies list

Collect root comments (those with no parent)

This approach ensures:

O(n) time complexity

Single database query

No recursive ORM calls

This satisfies the requirement:

“Loading a post with 50 nested comments should not trigger 50 SQL queries.”

2. The Math — Last 24 Hours Leaderboard
Karma Modeling

Karma is stored as event-based records, not as counters on the User model.

class KarmaEvent(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    value = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)


Examples:

Like on post → value = 5

Like on comment → value = 1

This design allows time-based aggregation without storing derived state.

Leaderboard Query (Last 24 Hours)

The leaderboard is calculated dynamically using Django ORM aggregation:

from django.utils.timezone import now
from datetime import timedelta
from django.db.models import Sum

last_24_hours = now() - timedelta(hours=24)

leaderboard = (
    KarmaEvent.objects
    .filter(created_at__gte=last_24_hours)
    .values("user__id", "user__username")
    .annotate(total_karma=Sum("value"))
    .order_by("-total_karma")[:5]
)


This ensures:

Only karma earned in the last 24 hours is counted

No cached or stale values

Accurate leaderboard at any point in time

This satisfies the constraint:

“Do not store Daily Karma in a simple integer field on the User model.”

3. Concurrency — Preventing Double Likes
Problem

Without safeguards, users could:

Like the same post/comment multiple times

Inflate karma through race conditions

Solution

Each like model enforces database-level uniqueness:

class PostLike(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("user", "post")


The same pattern is used for comment likes.

Database guarantees uniqueness

Race conditions are handled safely

No reliance on application-level checks alone

Karma events are created only after a successful like, ensuring consistency.

4. The AI Audit

AI tools were used to speed up development, but not blindly trusted.

Example Issue

An AI-generated leaderboard solution initially suggested:

Storing daily karma directly on the User model

Updating it on every like

This approach was rejected because:

It violates the requirement to calculate dynamically

It introduces consistency bugs

It fails for time-based queries (last 24 hours)

Fix

The solution was redesigned to:

Use event-based karma records

Aggregate dynamically using timestamps

Avoid cached counters entirely

This ensured correctness, explainability, and compliance with the problem constraints.

Final Notes

The backend prioritizes correctness and performance

The frontend is intentionally minimal and only demonstrates functionality

All complex logic is explainable and debuggable

This project was built to reflect real-world backend engineering practices, not just to satisfy surface-level requirements.

Status

Threaded comments: ✅

N+1 avoidance: ✅

Concurrency safety: ✅

Dynamic leaderboard: ✅

AI usage audited and corrected: ✅
