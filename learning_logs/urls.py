"""Defines URL patterns for learning_logs."""

from django.urls import path

from . import views

app_name = 'learning_logs'
urlpatterns = [
    #The home page
    path('', views.index, name='index'),
    #this page should show all topics
    path('topics/', views.topics, name='topics'),
    #single topic detail page
    path('topics/<int:topic_id>/', views.topic, name='topic'),
    #this page is for adding new topics
    path('new_topic/', views.new_topic, name='new_topic'),
    #this page is for adding a new entry
    path('new_entry/<int:topic_id>', views.new_entry, name='new_entry'),
    #this page is for editing entries.
    path('edit_entry/<int:entry_id>/', views.edit_entry, name='edit_entry'),
]