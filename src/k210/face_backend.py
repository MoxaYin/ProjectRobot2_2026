"""Contract for the lab-supplied K210 face model adapter.

Vendor model weights and the version-specific KPU API are not redistributed in
this repository. Put a compatible adapter beside this file named
``vendor_face_backend.py`` and implement ``FaceBackend.process(frame)``.
"""


class FaceBackend:
    def process(self, frame):
        """Return a FaceObservation or None for a K210 camera frame."""
        raise NotImplementedError


def load_backend():
    try:
        import vendor_face_backend
    except ImportError as exc:
        raise RuntimeError(
            "Install the licensed lab model adapter as vendor_face_backend.py"
        ) from exc
    return vendor_face_backend.FaceBackend()
