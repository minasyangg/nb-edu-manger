#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script to create all 13 educational platform collections with correct field types
according to NocoBase v2 API documentation

Usage:
  python create_all_collections.py
"""
import json
import subprocess
import time
import os
import sys

API_URL = "http://127.0.0.1:13001"
EXPORT_DIR = "exports/initial_state"

def get_token():
    try:
        with open('.env', 'r') as f:
            for line in f:
                if line.startswith('NOCOBASE_API_TOKEN='):
                    token = line.split('=')[1].strip().strip('"')
                    return token
    except:
        print("ERROR: Could not get token from .env")
        sys.exit(1)

TOKEN = get_token()

def curl_post(endpoint, data, filename="response"):
    """Execute POST request via curl"""
    temp_file = f"exports/initial_state/temp_curl_data.json"
    with open(temp_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    cmd = f'''curl -sS \
      -H "Authorization: Bearer {TOKEN}" \
      -H "Content-Type: application/json; charset=utf-8" \
      -d @"{temp_file}" \
      "{API_URL}{endpoint}" '''
    
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    
    response_file = f"exports/initial_state/{filename}.json"
    try:
        with open(response_file, 'w', encoding='utf-8') as f:
            f.write(result.stdout)
    except:
        pass
    
    os.remove(temp_file)
    
    try:
        return json.loads(result.stdout)
    except:
        print(f"ERROR parsing JSON for {endpoint}")
        if result.stdout:
            print(f"Response: {result.stdout[:100]}")
        return None

def create_collection(name, title):
    """Create collection"""
    print(f"\n[+] Creating collection '{name}'...")
    payload = {
        "name": name,
        "title": title,
        "inherit": False
    }
    response = curl_post("/api/collections:create", payload, f"create_collection_{name}")
    
    if response and response.get('data'):
        print(f"    OK - Collection created (ID: {response['data'].get('id')})")
        return True
    else:
        print(f"    ERROR - Failed to create collection")
        return False

def create_field(collection_name, field_name, field_type, field_title, **kwargs):
    """Create field in collection"""
    print(f"   |- Adding field '{field_name}' ({field_type})...")
    
    # Mapping of type to interface, x-component and uiSchema type
    ui_config_map = {
        "string": {"interface": "input", "x-component": "Input", "type": "string"},
        "text": {"interface": "textarea", "x-component": "TextArea", "type": "string"},
        "integer": {"interface": "number", "x-component": "InputNumber", "type": "number"},
        "bigInt": {"interface": "number", "x-component": "InputNumber", "type": "number"},
        "double": {"interface": "number", "x-component": "InputNumber", "type": "number"},
        "decimal": {"interface": "number", "x-component": "InputNumber", "type": "number"},
        "date": {"interface": "date", "x-component": "DatePicker", "type": "string"},
        "time": {"interface": "time", "x-component": "TimePicker", "type": "string"},
        "datetime": {"interface": "datetime", "x-component": "DatePicker", "type": "string"},
        "boolean": {"interface": "checkbox", "x-component": "Checkbox", "type": "boolean"},
        "belongsTo": {"interface": "m2o", "x-component": "Select", "type": "string"},
        "hasMany": {"interface": "o2m", "x-component": "AssociationField", "type": "string"},
        "hasOne": {"interface": "o2o", "x-component": "AssociationField", "type": "string"},
        "belongsToMany": {"interface": "m2m", "x-component": "AssociationField", "type": "string"},
    }
    
    ui_config = ui_config_map.get(field_type, {"interface": "input", "x-component": "Input", "type": "string"})
    
    payload = {
        "name": field_name,
        "interface": ui_config["interface"],
        "type": field_type,
        "uiSchema": {
            "type": ui_config["type"],
            "x-component": ui_config["x-component"],
            "title": field_title
        },
        "defaultValue": None,
        "primaryKey": False,
        "unique": False,
    }
    
    # Add optional parameters
    if "required" in kwargs:
        payload["required"] = kwargs["required"]
    if "target" in kwargs:
        payload["target"] = kwargs["target"]
    if "foreignKey" in kwargs:
        payload["foreignKey"] = kwargs["foreignKey"]
    
    response = curl_post(
        f"/api/collections/{collection_name}/fields:create",
        payload,
        f"create_field_{collection_name}_{field_name}"
    )
    
    if response and response.get('data'):
        print(f"       OK - Field created (ID: {response['data'].get('id')})")
        return True
    else:
        print(f"       ERROR")
        return False

def main():
    print("=" * 60)
    print("NocoBase Collection Setup (ALL 13 COLLECTIONS)")
    print("=" * 60)
    
    # ALL 13 collections in dependency order
    collections = [
        # 1. COURSES
        {
            "name": "courses",
            "title": "Курсы",
            "fields": [
                ("title", "string", "Название курса", {"required": True}),
                ("description", "text", "Описание", {}),
                ("teacher", "belongsTo", "Преподаватель", {"target": "users", "foreignKey": "teacherId"}),
            ]
        },
        # 2. LESSONS
        {
            "name": "lessons",
            "title": "Уроки",
            "fields": [
                ("title", "string", "Название урока", {"required": True}),
                ("description", "text", "Описание", {}),
                ("lessonNumber", "integer", "Номер урока", {"required": True}),
                ("course", "belongsTo", "Курс", {"target": "courses", "foreignKey": "courseId", "required": True}),
            ]
        },
        # 3. ASSIGNMENTS
        {
            "name": "assignments",
            "title": "Задания",
            "fields": [
                ("title", "string", "Название задания", {"required": True}),
                ("description", "text", "Описание", {}),
                ("deadline", "datetime", "Срок сдачи", {}),
                ("lesson", "belongsTo", "Урок", {"target": "lessons", "foreignKey": "lessonId", "required": True}),
            ]
        },
        # 4. GRADES
        {
            "name": "grades",
            "title": "Оценки",
            "fields": [
                ("score", "double", "Баллы", {}),
                ("teacherComment", "text", "Комментарий преподавателя", {}),
                ("submittedAt", "datetime", "Дата и время сдачи", {}),
                ("gradedAt", "datetime", "Дата и время проверки", {}),
                ("assignment", "belongsTo", "Задание", {"target": "assignments", "foreignKey": "assignmentId", "required": True}),
            ]
        },
        # 5. STUDENT_PROFILES
        {
            "name": "student_profiles",
            "title": "Профили учеников",
            "fields": [
                ("firstName", "string", "Имя", {"required": True}),
                ("lastName", "string", "Фамилия", {"required": True}),
                ("email", "string", "Email", {}),
                ("phone", "string", "Телефон", {}),
                ("enrollmentDate", "date", "Дата зачисления", {}),
                ("user", "belongsTo", "Пользователь", {"target": "users", "foreignKey": "userId"}),
            ]
        },
        # 6. TEACHER_PROFILES
        {
            "name": "teacher_profiles",
            "title": "Профили учителей",
            "fields": [
                ("firstName", "string", "Имя", {"required": True}),
                ("lastName", "string", "Фамилия", {"required": True}),
                ("email", "string", "Email", {}),
                ("phone", "string", "Телефон", {}),
                ("specialization", "string", "Специализация", {}),
                ("hireDate", "date", "Дата приема на работу", {}),
                ("user", "belongsTo", "Пользователь", {"target": "users", "foreignKey": "userId"}),
            ]
        },
        # 7. PARENT_PROFILES
        {
            "name": "parent_profiles",
            "title": "Профили родителей",
            "fields": [
                ("firstName", "string", "Имя", {"required": True}),
                ("lastName", "string", "Фамилия", {"required": True}),
                ("email", "string", "Email", {}),
                ("phone", "string", "Телефон", {}),
                ("relationship", "string", "Отношение к ребенку", {}),
                ("user", "belongsTo", "Пользователь", {"target": "users", "foreignKey": "userId"}),
            ]
        },
        # 8. CLASSES
        {
            "name": "classes",
            "title": "Классы",
            "fields": [
                ("name", "string", "Название класса", {"required": True}),
                ("grade", "integer", "Класс (ступень)", {}),
                ("description", "text", "Описание", {}),
                ("teacher", "belongsTo", "Классный руководитель", {"target": "teacher_profiles", "foreignKey": "teacherId"}),
            ]
        },
        # 9. TAXONOMIES
        {
            "name": "taxonomies",
            "title": "Справочники",
            "fields": [
                ("name", "string", "Название", {"required": True}),
                ("type", "string", "Тип справочника", {}),
                ("description", "text", "Описание", {}),
            ]
        },
        # 10. AI_AGENTS
        {
            "name": "ai_agents",
            "title": "AI-помощники",
            "fields": [
                ("name", "string", "Название", {"required": True}),
                ("description", "text", "Описание", {}),
                ("status", "string", "Статус", {}),
                ("createdAt", "datetime", "Дата создания", {}),
            ]
        },
        # 11. AI_AGENT_PROFILES
        {
            "name": "ai_agent_profiles",
            "title": "Профили AI",
            "fields": [
                ("name", "string", "Название профиля", {"required": True}),
                ("model", "string", "Модель", {}),
                ("temperature", "double", "Температура", {}),
                ("maxTokens", "integer", "Макс токены", {}),
                ("agent", "belongsTo", "AI-помощник", {"target": "ai_agents", "foreignKey": "agentId"}),
            ]
        },
        # 12. STATISTICS
        {
            "name": "statistics",
            "title": "Статистика",
            "fields": [
                ("metric", "string", "Метрика", {"required": True}),
                ("value", "double", "Значение", {}),
                ("date", "date", "Дата", {}),
                ("description", "text", "Описание", {}),
            ]
        },
        # 13. NOTIFICATIONS
        {
            "name": "notifications",
            "title": "Уведомления",
            "fields": [
                ("title", "string", "Заголовок", {"required": True}),
                ("message", "text", "Сообщение", {"required": True}),
                ("type", "string", "Тип", {}),
                ("read", "boolean", "Прочитано", {}),
                ("createdAt", "datetime", "Дата создания", {}),
                ("user", "belongsTo", "Пользователь", {"target": "users", "foreignKey": "userId"}),
            ]
        },
    ]
    
    # Create collections
    for coll in collections:
        if not create_collection(coll["name"], coll["title"]):
            print(f"WARNING - Skipping collection {coll['name']}")
            continue
        
        # Add fields
        for field_name, field_type, field_title, kwargs in coll["fields"]:
            create_field(coll["name"], field_name, field_type, field_title, **kwargs)
        
        time.sleep(0.3)
    
    print("\n" + "=" * 60)
    print("OK - All collections and fields created!")
    print("=" * 60)
    print("\nIMPORTANT: Restart NocoBase server!")
    print("   yarn dev")
    print("\nCheck in UI:")
    print("   http://localhost:13000/admin/settings/data-source-manager/main/collections")

if __name__ == "__main__":
    main()
