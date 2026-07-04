class Content:
    """Total user engagement metrics for a piece of digital content."""

    def __init__(self, title, views, avg_percent_watched, comments, is_new):
        self.title = title
        self.views = views
        self.avg_percent_watched = avg_percent_watched
        self.comments = comments
        self.is_new = is_new
