import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "thu_vien_chung")
    )
)

import xu_ly_so
print(xu_ly_so.kiem_tra_so_nguyen_to(17))

