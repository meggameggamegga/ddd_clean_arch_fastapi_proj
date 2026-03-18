class AppError(Exception):
    """Base application error"""

    @property
    def message(self):
        return "Unexpected application error occurred"


class RepoError(AppError):
    """An repo error"""


class CommitError(RepoError):
    """Commit error"""


class RollbackError(RepoError):
    """Rollback error"""
