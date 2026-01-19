import os
from pathlib import Path
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.slider import Slider
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.core.audio import SoundLoader
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.utils import platform
from kivy.lang import Builder

# Request Android permissions if on Android
if platform == 'android':
    from android.permissions import request_permissions, Permission
    request_permissions([
        Permission.READ_EXTERNAL_STORAGE,
        Permission.WRITE_EXTERNAL_STORAGE
    ])

class DeadSimpleMusicPlayer(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 10
        self.spacing = 10
        
        # Audio formats we support
        self.audio_extensions = ['.mp3', '.flac', '.wav', '.m4a', '.ogg', 
                                '.wma', '.aac', '.opus']
        
        # Track current song
        self.current_sound = None
        self.current_playlist = []
        self.current_index = -1
        self.is_playing = False
        self.seeking = False
        
        # Build UI
        self.build_ui()
        
        # Start update loop for progress
        Clock.schedule_interval(self.update_progress, 0.1)
        
    def build_ui(self):
        # Top section - File Browser
        browser_height = 300 if platform == 'android' else 400
        
        file_browser_label = Label(
            text='📁 BROWSE MUSIC FOLDERS',
            size_hint=(1, None),
            height=40,
            font_size='14sp',
            bold=True,
            color=(0, 0.953, 1, 1)  # #00f3ff cyan
        )
        self.add_widget(file_browser_label)
        
        # File chooser for browsing folders
        self.file_chooser = FileChooserListView(
            size_hint=(1, None),
            height=browser_height,
            dirselect=False,
            filters=['*.mp3', '*.flac', '*.wav', '*.m4a', '*.ogg', '*.wma', '*.aac', '*.opus']
        )
        
        # Set initial path
        if platform == 'android':
            # On Android, start in the Music folder or SD card
            music_path = '/storage/emulated/0/Music'
            if os.path.exists(music_path):
                self.file_chooser.path = music_path
        else:
            # On desktop, use home Music folder
            music_path = str(Path.home() / "Music")
            if os.path.exists(music_path):
                self.file_chooser.path = music_path
        
        self.file_chooser.bind(selection=self.file_selected)
        self.add_widget(self.file_chooser)
        
        # Song info label
        self.song_label = Label(
            text='No song loaded',
            size_hint=(1, None),
            height=60,
            font_size='13sp',
            bold=True,
            color=(0, 0.953, 1, 1)
        )
        self.add_widget(self.song_label)
        
        # Progress slider and time labels
        progress_layout = BoxLayout(size_hint=(1, None), height=40, spacing=5)
        
        self.time_label = Label(
            text='0:00',
            size_hint=(None, 1),
            width=50,
            font_size='12sp',
            color=(0, 0.953, 1, 1)
        )
        progress_layout.add_widget(self.time_label)
        
        self.progress_slider = Slider(
            min=0,
            max=100,
            value=0,
            size_hint=(1, 1)
        )
        self.progress_slider.bind(on_touch_down=self.slider_touch_down)
        self.progress_slider.bind(on_touch_up=self.slider_touch_up)
        progress_layout.add_widget(self.progress_slider)
        
        self.duration_label = Label(
            text='0:00',
            size_hint=(None, 1),
            width=50,
            font_size='12sp',
            color=(0, 0.953, 1, 1)
        )
        progress_layout.add_widget(self.duration_label)
        
        self.add_widget(progress_layout)
        
        # Control buttons
        button_layout = BoxLayout(size_hint=(1, None), height=60, spacing=10)
        
        self.prev_btn = Button(
            text='⏮ PREV',
            font_size='14sp',
            bold=True,
            disabled=True
        )
        self.prev_btn.bind(on_press=self.play_previous)
        button_layout.add_widget(self.prev_btn)
        
        self.play_btn = Button(
            text='▶ PLAY',
            font_size='16sp',
            bold=True,
            disabled=True
        )
        self.play_btn.bind(on_press=self.play_pause)
        button_layout.add_widget(self.play_btn)
        
        self.stop_btn = Button(
            text='■ STOP',
            font_size='14sp',
            bold=True,
            disabled=True
        )
        self.stop_btn.bind(on_press=self.stop)
        button_layout.add_widget(self.stop_btn)
        
        self.next_btn = Button(
            text='NEXT ⏭',
            font_size='14sp',
            bold=True,
            disabled=True
        )
        self.next_btn.bind(on_press=self.play_next)
        button_layout.add_widget(self.next_btn)
        
        self.add_widget(button_layout)
        
        # Volume control
        volume_layout = BoxLayout(size_hint=(1, None), height=50, spacing=10)
        
        volume_label = Label(
            text='🔊 VOLUME',
            size_hint=(None, 1),
            width=100,
            font_size='12sp',
            bold=True,
            color=(0, 0.953, 1, 1)
        )
        volume_layout.add_widget(volume_label)
        
        self.volume_slider = Slider(
            min=0,
            max=100,
            value=70,
            size_hint=(1, 1)
        )
        self.volume_slider.bind(value=self.change_volume)
        volume_layout.add_widget(self.volume_slider)
        
        self.volume_label = Label(
            text='70%',
            size_hint=(None, 1),
            width=60,
            font_size='13sp',
            bold=True,
            color=(0, 0.953, 1, 1)
        )
        volume_layout.add_widget(self.volume_label)
        
        self.add_widget(volume_layout)
        
    def file_selected(self, instance, selection):
        if not selection:
            return
        
        file_path = selection[0]
        
        # Check if it's an audio file
        file_ext = os.path.splitext(file_path)[1].lower()
        if file_ext not in self.audio_extensions:
            return
        
        # Build playlist from all audio files in the same directory
        directory = os.path.dirname(file_path)
        self.build_playlist(directory)
        
        # Find index of selected file
        try:
            self.current_index = self.current_playlist.index(file_path)
            self.play_current_song()
        except ValueError:
            pass
    
    def build_playlist(self, directory):
        """Build a playlist of all audio files in the directory"""
        self.current_playlist = []
        
        try:
            files = os.listdir(directory)
            for file in sorted(files):
                file_ext = os.path.splitext(file)[1].lower()
                if file_ext in self.audio_extensions:
                    full_path = os.path.join(directory, file)
                    self.current_playlist.append(full_path)
        except Exception as e:
            print(f"Error building playlist: {e}")
    
    def play_current_song(self):
        if self.current_index < 0 or self.current_index >= len(self.current_playlist):
            return
        
        file_path = self.current_playlist[self.current_index]
        
        # Stop current sound if playing
        if self.current_sound:
            self.current_sound.stop()
            self.current_sound.unload()
        
        # Load new sound
        self.current_sound = SoundLoader.load(file_path)
        
        if self.current_sound:
            # Set volume
            volume = self.volume_slider.value / 100.0
            self.current_sound.volume = volume
            
            # Play
            self.current_sound.play()
            self.is_playing = True
            
            # Bind to end of sound
            self.current_sound.bind(on_stop=self.on_sound_finished)
            
            # Update UI
            filename = os.path.basename(file_path)
            self.song_label.text = f'♪ NOW PLAYING: {filename}'
            self.play_btn.text = '⏸ PAUSE'
            self.play_btn.disabled = False
            self.stop_btn.disabled = False
            
            # Enable prev/next buttons
            self.prev_btn.disabled = (self.current_index <= 0)
            self.next_btn.disabled = (self.current_index >= len(self.current_playlist) - 1)
            
            # Set progress slider max
            self.progress_slider.max = self.current_sound.length
            self.duration_label.text = self.format_time(self.current_sound.length)
        else:
            self.song_label.text = f'⚠ Failed to load: {os.path.basename(file_path)}'
    
    def play_pause(self, instance):
        if not self.current_sound:
            return
        
        if self.is_playing:
            self.current_sound.stop()
            self.is_playing = False
            self.play_btn.text = '▶ PLAY'
        else:
            self.current_sound.play()
            self.is_playing = True
            self.play_btn.text = '⏸ PAUSE'
    
    def stop(self, instance):
        if self.current_sound:
            self.current_sound.stop()
            self.is_playing = False
            self.play_btn.text = '▶ PLAY'
            self.progress_slider.value = 0
            self.time_label.text = '0:00'
    
    def play_previous(self, instance):
        if self.current_index > 0:
            self.current_index -= 1
            self.play_current_song()
    
    def play_next(self, instance):
        if self.current_index < len(self.current_playlist) - 1:
            self.current_index += 1
            self.play_current_song()
    
    def on_sound_finished(self, instance):
        """Auto-advance to next song when current one finishes"""
        if self.current_index < len(self.current_playlist) - 1:
            self.play_next(None)
        else:
            self.song_label.text = '♪ PLAYLIST FINISHED'
            self.is_playing = False
            self.play_btn.text = '▶ PLAY'
    
    def change_volume(self, instance, value):
        self.volume_label.text = f'{int(value)}%'
        if self.current_sound:
            self.current_sound.volume = value / 100.0
    
    def update_progress(self, dt):
        """Update progress slider based on playback position"""
        if self.current_sound and self.is_playing and not self.seeking:
            position = self.current_sound.get_pos()
            self.progress_slider.value = position
            self.time_label.text = self.format_time(position)
    
    def slider_touch_down(self, instance, touch):
        if instance.collide_point(*touch.pos):
            self.seeking = True
    
    def slider_touch_up(self, instance, touch):
        if instance.collide_point(*touch.pos):
            self.seeking = False
            if self.current_sound:
                # Seek to the new position
                new_position = self.progress_slider.value
                self.current_sound.seek(new_position)
    
    def format_time(self, seconds):
        """Convert seconds to MM:SS format"""
        minutes = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{minutes}:{secs:02d}"


class DeadSimplePlayerApp(App):
    def build(self):
        # Set window background color
        Window.clearcolor = (0.05, 0.05, 0.05, 1)  # #0d0d0d
        
        return DeadSimpleMusicPlayer()
    
    def on_start(self):
        # Load styling
        try:
            Builder.load_file('deadsimpleplayer.kv')
        except:
            pass  # If .kv file not found, use defaults
        
        # Apply custom styling
        from kivy.core.text import LabelBase
        
        # Try to use JetBrains Mono if available, otherwise use default
        try:
            LabelBase.register(name='JetBrainsMono',
                             fn_regular='JetBrainsMono-Regular.ttf')
        except:
            pass  # Use default font if not found


if __name__ == '__main__':
    DeadSimplePlayerApp().run()
