#!/usr/bin/env python3
"""
Data Management Utility for AI Blog Assistant
This script helps you manage the stored data (knowledge base, chat history, uploaded files)
"""

import os
import json
import shutil
from datetime import datetime
import argparse

# Storage paths
STORAGE_DIR = "app_storage"
KNOWLEDGE_FILE = os.path.join(STORAGE_DIR, "knowledge_base.json")
CHAT_FILE = os.path.join(STORAGE_DIR, "chat_history.json")
UPLOADED_FILES_DIR = os.path.join(STORAGE_DIR, "uploaded_files")

def load_json_file(filepath):
    """Load JSON file safely"""
    try:
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        print(f"Error loading {filepath}: {e}")
    return []

def save_json_file(filepath, data):
    """Save JSON file safely"""
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Error saving {filepath}: {e}")
        return False

def view_data():
    """View all stored data"""
    print("=" * 60)
    print("📊 AI BLOG ASSISTANT - DATA OVERVIEW")
    print("=" * 60)
    
    # Knowledge Base
    knowledge_base = load_json_file(KNOWLEDGE_FILE)
    print(f"\n📚 KNOWLEDGE BASE: {len(knowledge_base)} documents")
    if knowledge_base:
        for i, doc in enumerate(knowledge_base, 1):
            upload_date = doc.get('uploaded_at', 'Unknown')[:10]
            print(f"  {i}. {doc['type'].upper()}: {doc['name']} (Uploaded: {upload_date})")
    else:
        print("  No documents stored")
    
    # Chat History
    chat_history = load_json_file(CHAT_FILE)
    print(f"\n💬 CHAT HISTORY: {len(chat_history)} conversations")
    if chat_history:
        for i, chat in enumerate(chat_history, 1):
            timestamp = chat.get('timestamp', 'Unknown')[:10]
            print(f"  {i}. {chat['user'][:50]}... (Generated: {timestamp})")
    else:
        print("  No conversations stored")
    
    # Uploaded Files
    if os.path.exists(UPLOADED_FILES_DIR):
        files = os.listdir(UPLOADED_FILES_DIR)
        print(f"\n📁 UPLOADED FILES: {len(files)} files")
        if files:
            for i, file in enumerate(files, 1):
                filepath = os.path.join(UPLOADED_FILES_DIR, file)
                size = os.path.getsize(filepath)
                print(f"  {i}. {file} ({size} bytes)")
        else:
            print("  No files stored")
    else:
        print(f"\n📁 UPLOADED FILES: Directory not found")
    
    print("\n" + "=" * 60)

def backup_data():
    """Create a backup of all data"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = f"backup_{timestamp}"
    
    print(f"🔄 Creating backup: {backup_dir}")
    
    try:
        # Create backup directory
        os.makedirs(backup_dir, exist_ok=True)
        
        # Copy storage directory
        if os.path.exists(STORAGE_DIR):
            shutil.copytree(STORAGE_DIR, os.path.join(backup_dir, "app_storage"))
            print(f"✅ Backup created successfully: {backup_dir}")
        else:
            print("⚠️ No data to backup (storage directory not found)")
            
    except Exception as e:
        print(f"❌ Backup failed: {e}")

def clear_data():
    """Clear all stored data"""
    print("🗑️ Clearing all stored data...")
    
    try:
        # Clear JSON files
        if os.path.exists(KNOWLEDGE_FILE):
            os.remove(KNOWLEDGE_FILE)
            print("✅ Knowledge base cleared")
        
        if os.path.exists(CHAT_FILE):
            os.remove(CHAT_FILE)
            print("✅ Chat history cleared")
        
        # Clear uploaded files
        if os.path.exists(UPLOADED_FILES_DIR):
            shutil.rmtree(UPLOADED_FILES_DIR)
            print("✅ Uploaded files cleared")
        
        # Remove storage directory if empty
        if os.path.exists(STORAGE_DIR) and not os.listdir(STORAGE_DIR):
            os.rmdir(STORAGE_DIR)
            print("✅ Storage directory removed")
            
        print("🎉 All data cleared successfully!")
        
    except Exception as e:
        print(f"❌ Error clearing data: {e}")

def restore_backup(backup_path):
    """Restore data from backup"""
    print(f"🔄 Restoring from backup: {backup_path}")
    
    try:
        if not os.path.exists(backup_path):
            print(f"❌ Backup not found: {backup_path}")
            return
        
        # Remove existing storage
        if os.path.exists(STORAGE_DIR):
            shutil.rmtree(STORAGE_DIR)
        
        # Restore from backup
        backup_storage = os.path.join(backup_path, "app_storage")
        if os.path.exists(backup_storage):
            shutil.copytree(backup_storage, STORAGE_DIR)
            print("✅ Backup restored successfully!")
        else:
            print("❌ Invalid backup format")
            
    except Exception as e:
        print(f"❌ Restore failed: {e}")

def main():
    parser = argparse.ArgumentParser(description="Manage AI Blog Assistant data")
    parser.add_argument("action", choices=["view", "backup", "clear", "restore"], 
                       help="Action to perform")
    parser.add_argument("--backup-path", help="Path to backup for restore action")
    
    args = parser.parse_args()
    
    if args.action == "view":
        view_data()
    elif args.action == "backup":
        backup_data()
    elif args.action == "clear":
        confirm = input("⚠️ Are you sure you want to clear ALL data? (yes/no): ")
        if confirm.lower() == "yes":
            clear_data()
        else:
            print("❌ Operation cancelled")
    elif args.action == "restore":
        if not args.backup_path:
            print("❌ Please provide backup path with --backup-path")
        else:
            restore_backup(args.backup_path)

if __name__ == "__main__":
    main()
