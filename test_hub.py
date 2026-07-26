import os
import unittest
from knowledge_hub import KnowledgeHub

class TestKnowledgeHub(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_notes.json"

        if os.path.exists(self.test_file) :
            os.remove(self.test_file)

        self.hub = KnowledgeHub(self.test_file)

    def tearDown(self):
        if os.path.exists(self.test_file) :
            os.remove(self.test_file)

    def test_create_note(self):

        self.hub.create_note("python","code","test the code")
        notes = self.hub.get_all_notes()

        self.assertEqual(len(notes),1)
        self.assertEqual(notes[0]["id"],1)
        self.assertEqual(notes[0]["title"],"python")
        self.assertEqual(notes[0]["category"],"code")        
        self.assertEqual(notes[0]["content"],"test the code")

    def test_get_note(self):

        self.hub.create_note("python","code","test the code")

        note = self.hub.get_note(1)

        self.assertIsNotNone(note)
        self.assertEqual(note["title"],"python")
        self.assertEqual(note["category"],"code")        
        self.assertEqual(note["content"],"test the code")

    def test_get_missing_note(self):

        self.hub.create_note("python","code","test the code")
        
        note = self.hub.get_note(99)
        self.assertIsNone(note)

    def test_delete_note(self):

        self.hub.create_note("a","b","c")

        self.assertTrue(self.hub.delete_note(1))
        self.assertIsNone(self.hub.get_note(1))
        self.assertEqual(len(self.hub.get_all_notes()), 0)

    def test_delete_missing_note(self):

        self.hub.create_note("a","b","c")
        
        self.assertFalse(self.hub.delete_note(99))

    def test_persistence_after_restart(self):

        self.hub.create_note("a","b","c")

        new_hub = KnowledgeHub(self.test_file)

        note = new_hub.get_note(1)
        self.assertIsNotNone(note)
        self.assertEqual(note["title"],"a")
        self.assertEqual(note["category"],"b")
        self.assertEqual(note["content"],"c")
        self.assertEqual(note["id"],1)

    def test_deleted_note_stays_deleted_after_restart(self):

        self.hub.create_note("a","b","c")

        deleted = self.hub.delete_note(1)

        new_hub = KnowledgeHub(self.test_file)

        notes = new_hub.get_all_notes()

        self.assertTrue(deleted)
        self.assertIsNone(new_hub.get_note(1))
        self.assertListEqual(notes,[])

    def test_new_note_gets_highest_id_after_deletion_and_restart(self):

        self.hub.create_note("a","b","c")
        self.hub.create_note("a","b","c")
        self.hub.create_note("a","b","c")

        deleted = self.hub.delete_note(2)

        self.assertTrue(deleted)

        new_hub = KnowledgeHub(self.test_file)

        new_hub.create_note("a","b","c")

        self.assertEqual(new_hub.id,4)


if __name__ == "__main__" :
    unittest.main()