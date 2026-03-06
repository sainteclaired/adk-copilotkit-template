"""SurrealDB helper class for shared database logic."""
import os
from contextlib import contextmanager
from surrealdb import Surreal

class SurrealClient:
    """A helper class to manage SurrealDB connections and authentication."""
    
    def __init__(self, url, user, password, namespace, database):
        """
        Initialize the client with connection parameters.
        Parameters are passed in explicitly to support multiple databases or sources.
        """
        self.url = url
        self.user = user
        self.password = password
        self.namespace = namespace
        self.database = database

    @contextmanager
    def authenticated_connection(self):
        """
        A context manager that yields an authenticated SurrealDB connection.
        Handles connection opening, signin, database selection, and automatic cleanup.
        """
        if not all([self.url, self.user, self.password, self.namespace, self.database]):
            raise ValueError("SurrealDB connection parameters are not fully provided.")
            
        with Surreal(self.url) as sdb:
            # Note: We use 'username' and 'password' keys which are standard for the Python client signin
            sdb.use(self.namespace, self.database)
            sdb.signin({
                "username": self.user,
                "password": self.password,
            })
            yield sdb

    def is_mock_mode(self) -> bool:
        """Returns True if the client parameters suggest a local/empty setup."""
        return not self.url or "localhost" in self.url
