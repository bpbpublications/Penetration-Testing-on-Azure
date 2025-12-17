@app.route('/download', methods=['GET'])
def download_file_secure():
    file_id = request.args.get('file_id')
    file_info = files_db.get(file_id)
    if file_info:
        # Check if the current user owns the file
        if file_info["owner"] == current_user:
            return jsonify({"file_name": file_info["file_name"]})
        Else:
            return jsonify({"error": "Unauth access"}), 403
    Else:
        return jsonify({"error": "File not found"}), 404
