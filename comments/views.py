from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.views import View

from .models import Comment
from blog.models import Post


class CommentCreateView(View):

    def get(self, request, post_id):

        post = get_object_or_404(
            Post,
            id=post_id
        )

        return render(
            request,
            'comments/comment_form.html',
            {
                'post': post
            }
        )

    def post(self, request, post_id):

        post = get_object_or_404(
            Post,
            id=post_id
        )

        content = request.POST.get('content')

        Comment.objects.create(
            author=request.user,
            post=post,
            content=content
        )

        return redirect(
            'blog:post_detail',
            slug=post.slug
        )


class CommentListView(View):

    def get(self, request, post_id):

        post = get_object_or_404(
            Post,
            id=post_id
        )

        comments = Comment.objects.filter(
            post=post
        ).order_by('-created_at')

        return render(
            request,
            'comments/comment_list.html',
            {
                'post': post,
                'comments': comments
            }
        )


class CommentDetailView(View):

    def get(self, request, pk):

        comment = get_object_or_404(
            Comment,
            pk=pk
        )

        return render(
            request,
            'comments/comment_detail.html',
            {
                'comment': comment
            }
        )


class CommentUpdateView(View):

    def get(self, request, pk):

        comment = get_object_or_404(
            Comment,
            pk=pk,
            author=request.user
        )

        return render(
            request,
            'comments/comment_form.html',
            {
                'comment': comment,
                'post': comment.post
            }
        )

    def post(self, request, pk):

        comment = get_object_or_404(
            Comment,
            pk=pk,
            author=request.user
        )

        content = request.POST.get('content')

        comment.content = content

        comment.save()

        return redirect(
            'comment_detail',
            pk=comment.pk
        )


class CommentDeleteView(View):

    def get(self, request, pk):

        comment = get_object_or_404(
            Comment,
            pk=pk,
            author=request.user
        )

        return render(
            request,
            'comments/comment_delete.html',
            {
                'comment': comment
            }
        )

    def post(self, request, pk):

        comment = get_object_or_404(
            Comment,
            pk=pk,
            author=request.user
        )

        post = comment.post

        comment.delete()

        return redirect(
            'comment_list',
            post_id=post.id
        )