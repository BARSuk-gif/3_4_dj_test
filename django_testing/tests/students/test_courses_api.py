import pytest

# проверка получения первого курса (retrieve-логика)
@pytest.mark.django_db
def test_get_course(api_client, course_factory):
    # Создаем курс через фабрику
    course = course_factory(name='python')
    
    # Делаем запрос через тестовый клиент(Строим урл для retrieve-запроса)
    response = api_client.get(f"/api/v1/courses/{course.id}/")

    assert response.status_code == 200
    data = response.json()
    assert data['name'] == 'python'

# проверка получения списка курсов (list-логика)
@pytest.mark.django_db
def test_get_list_courses(api_client, course_factory):
    # Создаем курсы через фабрику
    courses = course_factory(_quantity=15)

    # Делаем запрос
    response = api_client.get("/api/v1/courses/")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == len(courses)
    for i, m in enumerate(data):
        assert m['name'] == courses[i].name


# проверка фильтрации списка курсов по id
@pytest.mark.django_db
def test_filter_courses_id(api_client, course_factory):
    # Создаем курсы через фабрику
    courses = course_factory(_quantity=10) 

    # передаем ID одного курса в фильтр
    course_id = courses[6].id
    response = api_client.get(f"/api/v1/courses/?id={course_id}")

    # проверка результата запроса с фильтром
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]['id'] == course_id 


# проверка фильтрации списка курсов по name
@pytest.mark.django_db
def test_filter_courses_name(api_client, course_factory):
    courses = course_factory(_quantity=10) 

    course_name = courses[2].name
    response = api_client.get(f"/api/v1/courses/?name={course_name}")

    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    for course in data:
        assert course['name'] == course_name  


# тест успешного создания курса
@pytest.mark.django_db
def test_create_course(api_client):
    create_data = {'name': 'Java'}
    response = api_client.post("/api/v1/courses/", data=create_data)

    assert response.status_code == 201
    data = response.json()
    assert data['name'] == 'Java'
    # Проверяем, что курс действительно создался
    course_id = data['id']
    response = api_client.get(f"/api/v1/courses/{course_id}/")
    assert response.status_code == 200

#  тест успешного обновления курса
@pytest.mark.django_db
def test_update_course(api_client, course_factory):
    course = course_factory(name='python')
    update_data = {'name': 'Java'}
    
    response = api_client.put(f"/api/v1/courses/{course.id}/", data=update_data)

    assert response.status_code == 200
    data = response.json()  
    assert data['name'] == 'Java'
        

#  тест успешного удаления курса
@pytest.mark.django_db
def test_delete_course(api_client, course_factory):
    course = course_factory(name='C++')
    
    response = api_client.delete(f"/api/v1/courses/{course.id}/")

    assert response.status_code == 204

    # Проверяем, что курс действительно удален
    response = api_client.get(f"/api/v1/courses/{course.id}/")
    assert response.status_code == 404   
    
 
# Ограничить число студентов на курсе
@pytest.mark.parametrize('num_students,expected_status',[
    (5, 201),    # успешное создание (5 < 20)
    (20, 201),   # успешное создание (20 = 20)
    (21, 400),   # ошибка валидации (21 > 20)
])

@pytest.mark.django_db
def test_student_create_validation(api_client, student_factory, settings, num_students, expected_status):
    students = student_factory(_quantity=num_students)
    students_id = [student.id for student in students]

    course_data = {
        'name': 'Test Course',
        'students': students_id
    }

    response = api_client.post("/api/v1/courses/", course_data)

    assert response.status_code == expected_status
    
    if expected_status == 201:
        data = response.json()
        assert len(data['students']) == num_students
    else:
        data = response.json()
        assert 'students' in data or 'non_field_errors' in data

    
