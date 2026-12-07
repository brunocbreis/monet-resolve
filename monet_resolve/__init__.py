"""monet-resolve: the DaVinci Resolve scripting API plus the functions it is missing.

Same objects as Blackmagic's API (Resolve, Project, Timeline, TimelineItem, MediaPool ...), same
vocabulary, no subclassing. Functions take those objects as arguments and return plain data.
Importing this package does not connect to Resolve; call `connect()` for that.
"""
from .connect import connect, ResolveNotRunning
from . import qc, ui
from ._util import (VIDEO_PROPS, add_tracks_until, clean_name, find_timeline, items, list_timelines, save, tc,
                    source_frames, tc_seconds, timeline_fps, track_locks)
from .projects import load_project, map_project
from .timelines import map_timeline, backup_timeline, place_playhead, refresh_timeline, clear_media_pool_selection
from .media import (walk_folders, list_bins, find_bin, find_clip, import_to_bin, import_file_once, replace_clip_file,
                    cleanup_scratch)
from .assembly import (build_synced_cut, close_gap_ripple, find_destination_track, set_destination_track,
                       insert_fusion_comp_at, nest_timeline_over_placeholder)
from .titles import (insert_fusion_title, insert_fusion_composition, title_fitted_to_clip, retrim_title)
from .audio import (sync_external_audio, set_clip_audio_mapping, audio_crossfades, place_music)
from .transcription import transcribe_clip, transcribe_words, transcribe_timeline_range
from .edit import freeze_item
from .color import set_input_color_space, export_stills
from .render import render_frame_tiff, render_timeline_mp4
from .transitions import build_push, add_push_transition
from .clips import (append_exact, link_av_pairs, extend_clip, join_clips, shift_markers, ripple_insert, split_at, items_in_range,
                    place_still)

__version__ = "0.2.0"
