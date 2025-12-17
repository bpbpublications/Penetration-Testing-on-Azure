import logging
logging.basic config(level=logging.INFO, format='%(asctime)s - %(message)s')
@app.route('/download', methods=['GET'])
def download_file_with_logging():
    file_id = request.args.get('file_id')
    file_info = files_db.get(file_id)
    if file_info:
        if file_info["owner"] == current_user:
            logging.info(f"User {current_user} accessed file {file_id}")
            return jsonify({"file_name": file_info["file_name"]})
        else:
            Logging.warning(f"Unauthorized access attempt by {current_user} for file {file_id}")
            return jsonify({"error": "Unauthorized access"}), 403
    else:
        Logging.error(f"File {file_id} not found")
        return jsonify({"error": "File not found"}), 404
