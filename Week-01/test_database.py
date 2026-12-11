from database import init_db, add_application_db, get_applications_db

def test_database(tmp_path):
    test_db= tmp_path / "test.db"
    init_db(test_db)
    add_application_db("Cisco", "Network Engineer", test_db)
    applications = get_applications_db(test_db)
    assert len(applications) == 1
    assert applications[0][1] == "Cisco"

