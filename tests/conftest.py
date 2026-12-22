from functools import wraps

from docker.models.containers import Container
from pytest import fixture
from yellowbox.containers import create_and_pull as _create_and_pull, is_removed


@fixture
def create_and_pull():
    """A wrapper around yellowbox's create_and_pull, to ensure that all created containers are removed"""
    created: list[Container] = []

    @wraps(_create_and_pull)
    def ret(*args, **kwargs):
        container = _create_and_pull(*args, **kwargs)
        created.append(container)
        return container

    yield ret
    for container in created:
        if not is_removed(container):
            container.remove(force=True, v=True)
