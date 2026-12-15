"""Render the channel banner's characters (transparent PNGs) -> bounce/out/thumbs/<name>_full.png"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bounce", "tools"))
import thumb
thumb.CHARS = {
    "b_gus":  dict(avatar="gus",  face="joy",  pose="both_arms_up", yaw=-8),
    "b_nora": dict(avatar="nora", face="grin", pose="hips", yaw=18),
    "b_jax":  dict(avatar="jax",  face="smug", pose="arms_crossed", yaw=-18),
    "b_dad":  dict(avatar="dad",  face="shock", pose="hands_on_face", yaw=14),
}
sys.argv = [sys.argv[0], "render", "--res", "1600", "--samples", "24", "--engine", "eevee"]
thumb.main()
