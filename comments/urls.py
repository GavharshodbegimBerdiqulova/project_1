from django.urls import path
from .views import CommentCreateView, CommentListView, CommentDetailView, CommentDeleteView, CommentUpdateView


urlpatterns = [
    path('create/<int:post_id>/', CommentCreateView.as_view(), name='comment_create'),
    path('list/<int:post_id>/',CommentListView.as_view(),name='comment_list'),
    path(
        'detail/<int:pk>/',
        CommentDetailView.as_view(),
        name='comment_detail'
    ),
    path(
    'delete/<int:pk>/',
    CommentDeleteView.as_view(),
    name='comment_delete'
    ),
    path(
        'update/<int:pk>/',
        CommentUpdateView.as_view(),
        name='comment_update'
    ),



]