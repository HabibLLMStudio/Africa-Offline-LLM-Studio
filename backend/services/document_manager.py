import os

UPLOAD_FOLDER = "uploads"


class DocumentManager:

    def list_documents(self):

        if not os.path.exists(UPLOAD_FOLDER):
            return []

        return os.listdir(UPLOAD_FOLDER)

    def delete_document(self, filename):

        filepath = os.path.join(
            UPLOAD_FOLDER,
            filename
        )

        if os.path.exists(filepath):
            os.remove(filepath)
            return True

        return False


document_manager = DocumentManager()