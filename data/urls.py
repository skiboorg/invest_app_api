from rest_framework.routers import DefaultRouter
from .views import (
    ProjectTypeViewSet,
    FundingFormatViewSet,
    ProjectViewSet,
    FavoriteProjectViewSet,
    ProjectTicketViewSet,
    ProjectFileViewSet,
)

router = DefaultRouter()
router.register(r"project-types", ProjectTypeViewSet)
router.register(r"funding-formats", FundingFormatViewSet)
router.register(r"projects", ProjectViewSet)
router.register(r"favorites", FavoriteProjectViewSet)
router.register(r"tickets", ProjectTicketViewSet)
router.register(r"project-files", ProjectFileViewSet)

urlpatterns = router.urls
