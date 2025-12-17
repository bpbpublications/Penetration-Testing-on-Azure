import uuid
files_db = {
    "b90f1d14-6f43-44b5-8b35-764edc1e6f34": {"owner": "user1", "file_name": "user1_document.pdf"},
    "a4578dc7-dfdc-4c3b-a917-b37e3e75bb67": {"owner": "user2", "file_name": "user2_document.pdf"},
}
@app.route('/download', methods=['GET'])
def download_file_with_uuid():
    file_id = request.args.get('file_id')
    file_info = files_db.get(file_id)

    if file_info:
        if file_info["owner"] == current_user:
            return jsonify({"file_name": file_info["file_name"]})
        Else:
            return jsonify({"error": "Unauth access"}), 403
    Else:
        return jsonify({"error": "File not found"}), 404
