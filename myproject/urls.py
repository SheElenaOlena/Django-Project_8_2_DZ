from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from myproject.views import (CategoryViewSet, Category, RetrieveUpdateDestroyAPIView,
                             CategoryListCreateAPIView,
                             SubTaskDetailUpdateDeleteView, SubTaskListCreateAPIView,
                             TaskRetrieveUpdateDestroyAPIView, TaskListCreateAPIView,
                             FilteredSubTaskListApiView, SubTaskListApiView,
                             TaskView, home_view, hello_view, task_create,
                             task_list, task_detail, task_count, task_stats, CategoryViewSet,
                             CategoryRetrieveUpdateDestroyAPIView, TaskDetailAPIView)


router = DefaultRouter()
router.register('categories', CategoryViewSet, basename='category')







urlpatterns = [
    path('', include(router.urls)),

    # Список задач и создание
    path('tasks', TaskListCreateAPIView.as_view(), name='task-list-create'),

    # Детальный просмотр, обновление, удаление задачи
    path('<int:pk>/', TaskRetrieveUpdateDestroyAPIView.as_view(), name='task-detail'),

    # Статистика и аналитика
    path('count/', task_count, name='task-count'),
    path('stats/', task_stats, name='task-stats'),

    # Список подзадач + создание
    path('subtasks/', SubTaskListCreateAPIView.as_view(), name='subtask-list-create'),

    # Фильтр подзадач
    path('subtasks/filtered/', FilteredSubTaskListApiView.as_view(), name='subtask-filtered'),

    # Обновление и удаление конкретной подзадачи
    path('subtasks/<int:pk>/', SubTaskDetailUpdateDeleteView.as_view(), name='subtask-detail-update-delete'),
 # Список категорий и создание новой
    path('categories/', CategoryListCreateAPIView.as_view(), name='category-list-create'),

    # Получение, обновление и удаление конкретной категории
    path('categories/<int:pk>/', CategoryRetrieveUpdateDestroyAPIView.as_view(), name='category-detail'),
    path('tasks/', TaskView.as_view()),
    path('tasks/<int:pk>/', TaskDetailAPIView.as_view(), name='task-detail'),
   ]


