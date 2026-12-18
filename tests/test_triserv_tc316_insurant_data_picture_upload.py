"""TC-316 Insurant Data - Picture upload

qTest: project 251591 (Tricentis One Testing), TC-316, folder 14418245 (Triserv).

Scenario: An image can be attached.
Verified live against https://sampleapp.tricentis.com/101/ (public demo app, no login).
"""
from triserv_common import goto_insurant, open_vehicle_form, wait_until


def test_insurant_data_picture_upload(tb):
    """TC-316 Insurant Data - Picture upload

    An image can be attached.
    """
    with tb.group("Complete Enter Vehicle Data with valid values and click Next to Enter Insurant Data"):
        page = open_vehicle_form(tb, "automobile")
        goto_insurant(page)
    with tb.group("Click Open next to Picture and choose the JPG: the file dialog closes"):
        # A native file dialog cannot be driven from the page, so the chosen file is put into the
        # (hidden) file input the way the dialog would, and the app's change handler is triggered.
        page.javascript(
            "const bytes=Uint8Array.from(atob('/9j/4AAQSkZJRgABAQEASABIAAD/2wBDAP//////////////////////////////////////////////////////////////////////////////////////wgALCAABAAEBAREA/8QAFBABAAAAAAAAAAAAAAAAAAAAAP/aAAgBAQABPxA='),c=>c.charCodeAt(0));"
            "const dt=new DataTransfer();dt.items.add(new File([bytes],'photo.jpg',{type:'image/jpeg'}));"
            "const input=document.getElementById('picturecontainer');input.files=dt.files;"
            "input.dispatchEvent(new Event('change',{bubbles:true}));return 'ok'")
    with tb.group("Check the Picture field: the selected file name is displayed"):
        wait_until(page, "document.getElementById('picture').value.includes('photo.jpg')",
                   timeout=15, message="the picture file name to be shown")
