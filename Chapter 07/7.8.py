user_roles = {
    "user1": "viewer",
    "user2": "editor",
}
@app.route('/download', methods=['GET'])
def download_file_with_roles():
    file_id = request.args.get('file_id')
    file_info = files_db.get(file_id)
    if file_info:
        user_role = user_roles.get(current_user)
        # Only allow "viewer" or "editor" roles to access files
        If user_role in ["viewer", "editor"] and file_info["owner"] == current_user:
            return jsonify({"file_name": file_info["file_name"]})
        Else:
            return jsonify({"error": "Unauth access"}), 403
    Else:
        return jsonify({"error": "File not found"}), 404
