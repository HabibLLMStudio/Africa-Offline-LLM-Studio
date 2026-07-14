"""
=========================================================
Local LLM Studio

Database Manager

Author: Habib Aliyu Yunus
Competition:
Africa Deep Tech Laptop LLM Challenge 2026

=========================================================
"""

import sqlite3
from datetime import datetime

from config import DATABASE_PATH


class DatabaseManager:

    def __init__(self):

        self.connection = sqlite3.connect(
            DATABASE_PATH,
            check_same_thread=False
        )

        self.connection.row_factory = sqlite3.Row

        self.cursor = self.connection.cursor()

        self.create_tables()

    # =====================================================
    # CREATE TABLES
    # =====================================================

    def create_tables(self):

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS conversations (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT NOT NULL,

            created_at TEXT,

            updated_at TEXT

        )

        """)

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS messages (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            conversation_id INTEGER,

            role TEXT,

            content TEXT,

            timestamp TEXT,

            FOREIGN KEY(conversation_id)
            REFERENCES conversations(id)

        )

        """)

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS settings (

            id INTEGER PRIMARY KEY,

            theme TEXT,

            model TEXT,

            temperature REAL

        )

        """)

        self.connection.commit()

    # =====================================================
    # CONVERSATIONS
    # =====================================================

    def create_conversation(self, title):

        now = datetime.now().isoformat()

        self.cursor.execute("""

        INSERT INTO conversations
        (title, created_at, updated_at)

        VALUES (?, ?, ?)

        """, (title, now, now))

        self.connection.commit()

        return self.cursor.lastrowid

    def get_conversations(self):

        self.cursor.execute("""

        SELECT *

        FROM conversations

        ORDER BY updated_at DESC

        """)

        return self.cursor.fetchall()

    def rename_conversation(self, conversation_id, new_title):

        now = datetime.now().isoformat()

        self.cursor.execute("""

        UPDATE conversations

        SET

            title=?,

            updated_at=?

        WHERE id=?

        """, (new_title, now, conversation_id))

        self.connection.commit()

    def delete_conversation(self, conversation_id):

        self.cursor.execute("""

        DELETE FROM messages

        WHERE conversation_id=?

        """, (conversation_id,))

        self.cursor.execute("""

        DELETE FROM conversations

        WHERE id=?

        """, (conversation_id,))

        self.connection.commit()

    # =====================================================
    # MESSAGES
    # =====================================================

    def save_message(self,
                     conversation_id,
                     role,
                     content):

        timestamp = datetime.now().isoformat()

        self.cursor.execute("""

        INSERT INTO messages

        (

            conversation_id,

            role,

            content,

            timestamp

        )

        VALUES (?, ?, ?, ?)

        """, (

            conversation_id,

            role,

            content,

            timestamp

        ))

        self.connection.commit()

    def get_messages(self, conversation_id):

        self.cursor.execute("""

        SELECT *

        FROM messages

        WHERE conversation_id=?

        ORDER BY id ASC

        """, (conversation_id,))

        return self.cursor.fetchall()

    # =====================================================
    # SETTINGS
    # =====================================================

    def save_settings(
        self,
        theme,
        model,
        temperature
    ):

        self.cursor.execute("""

        INSERT OR REPLACE INTO settings

        (

            id,

            theme,

            model,

            temperature

        )

        VALUES (1, ?, ?, ?)

        """, (

            theme,

            model,

            temperature

        ))

        self.connection.commit()

    def get_settings(self):

        self.cursor.execute("""

        SELECT *

        FROM settings

        WHERE id=1

        """)

        return self.cursor.fetchone()

    # =====================================================
    # CLOSE
    # =====================================================

    def close(self):

        self.connection.close()


database = DatabaseManager()