from pybricks.parameters import Color

from wrotools import db, yellowTowers, watch, resetDB, hub,moveAttachmentArms, \
    scanning,artifactPickup, iForgot, firstPairArtifact, \
     calibration2, theRestofUs, calibrate, scanHSV, wait, multitask, async_wrapper
from pybricks.tools import run_task
import gc

async def main():
    await db.straight(250)
    await moveAttachmentArms(40, -150)
    await db.straight(-100)
    await moveAttachmentArms(40,-550)
    #await multitask(
    #    async_wrapper (db.straight, -250),
    #    (moveAttachmentArms, 40 , -300))
    await db.turn(135)
    db.settings(600,600,200,200)
    await db.straight(1000)
# 36, 71, 10 (35, 71, 24) Y
# 216, 88, 60 (218, 92, 40) B
# 350, 86, 33 (350, 78, 5) R
# (154, 81, 58)

run_task(main())