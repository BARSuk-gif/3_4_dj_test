import pytest

@pytest.fixture
def api_client():
    """Фикстура для клиента API""" 
    from  rest_framework.test import APIClient   
    return APIClient()



@pytest.fixture
def course_factory():
    from model_bakery import baker
    def factory(**kwargs):
        return baker.make("Course", **kwargs)
    return factory


@pytest.fixture
def student_factory():
    from model_bakery import baker
    def factory(*args, **kwargs):
        return baker.make("Student", *args, **kwargs)
    return factory

