
from job_application_tracker import add_application, update_status, save_applications, load_applications


def test_add_application():
    applications = []

    add_application(applications, "Siemens", "Junior Developer")

    assert len(applications) == 1
    assert applications[0]["company"] == "Siemens"
    assert applications[0]["status"] == "Applied"

def test_update_status():
    applications=[]
    add_application(applications,"Google","Python Developer")
    assert update_status(applications, "Google", "Interview") is True
    assert applications[0]["status"] == "Interview"

def test_save_and_load(tmp_path):
    filename = tmp_path / "test_applications.json"
    applications=[]
    add_application(applications, "Cisco", "Network Engineer")
    save_applications(applications, filename)
    loaded = load_applications(filename)
    assert len(loaded)==1
    assert loaded == applications

    