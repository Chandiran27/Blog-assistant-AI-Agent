import re
import os
import tempfile
from typing import Optional, Dict, Any
try:
    from youtube_transcript_api import YouTubeTranscriptApi
    YOUTUBE_TRANSCRIPT_AVAILABLE = True
except ImportError:
    YOUTUBE_TRANSCRIPT_AVAILABLE = False
    print("Warning: youtube_transcript_api not available, using fallback methods")
from pytube import YouTube
import speech_recognition as sr
from pydub import AudioSegment
import requests

class YouTubeTranscriber:
    """Free YouTube video transcriber using multiple fallback methods"""
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.supported_formats = ['mp4', 'webm']
    
    def get_video_id(self, url: str) -> str:
        """
        Extract video ID from YouTube URL
        
        Args:
            url (str): YouTube URL
            
        Returns:
            str: Video ID
        """
        # Handle different YouTube URL formats
        patterns = [
            r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)',
            r'youtube\.com\/watch\?.*v=([^&\n?#]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        raise ValueError("Invalid YouTube URL format")
    
    def get_transcript(self, url: str) -> str:
        """
        Get transcript from YouTube video using multiple methods
        
        Args:
            url (str): YouTube video URL
            
        Returns:
            str: Video transcript
        """
        video_id = self.get_video_id(url)
        
        # Method 1: Try YouTube Transcript API (free)
        try:
            transcript = self._get_transcript_api(video_id)
            if transcript:
                return transcript
        except Exception as e:
            print(f"Transcript API failed: {str(e)}")
        
        # Method 2: Try downloading audio and transcribing (free)
        try:
            transcript = self._download_and_transcribe(url)
            if transcript:
                return transcript
        except Exception as e:
            print(f"Audio transcription failed: {str(e)}")
        
        # Method 3: Try web scraping for captions (free)
        try:
            transcript = self._scrape_captions(url)
            if transcript:
                return transcript
        except Exception as e:
            print(f"Caption scraping failed: {str(e)}")
        
        raise Exception("Could not extract transcript using any available method")
    
    def _get_transcript_api(self, video_id: str) -> Optional[str]:
        """
        Get transcript using YouTube Transcript API
        
        Args:
            video_id (str): YouTube video ID
            
        Returns:
            str: Transcript text
        """
        if not YOUTUBE_TRANSCRIPT_AVAILABLE:
            print("YouTube Transcript API not available")
            return None
        try:
            # Try to get transcript in English first
            transcript_list = YouTubeTranscriptApi.get_transcript(video_id, languages=['en'])
            
            if not transcript_list:
                # Try without language specification
                transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
            
            if transcript_list:
                # Combine all transcript segments
                full_transcript = ' '.join([segment['text'] for segment in transcript_list])
                return self._clean_transcript(full_transcript)
            
            return None
            
        except Exception as e:
            print(f"Transcript API error: {str(e)}")
            return None
    
    def _download_and_transcribe(self, url: str) -> Optional[str]:
        """
        Download audio and transcribe using speech recognition
        
        Args:
            url (str): YouTube video URL
            
        Returns:
            str: Transcribed text
        """
        try:
            # Download audio using pytube
            yt = YouTube(url)
            
            # Get audio stream
            audio_stream = yt.streams.filter(only_audio=True).first()
            if not audio_stream:
                raise Exception("No audio stream available")
            
            # Download to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_file:
                audio_stream.download(output_path=os.path.dirname(tmp_file.name), 
                                    filename=os.path.basename(tmp_file.name))
                audio_path = tmp_file.name
            
            try:
                # Convert to WAV for speech recognition
                audio = AudioSegment.from_file(audio_path)
                
                # Split audio into chunks (speech recognition has limits)
                chunk_length_ms = 30000  # 30 seconds
                chunks = [audio[i:i + chunk_length_ms] for i in range(0, len(audio), chunk_length_ms)]
                
                transcript_parts = []
                
                for i, chunk in enumerate(chunks):
                    # Export chunk to temporary WAV file
                    with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as chunk_file:
                        chunk.export(chunk_file.name, format='wav')
                        
                        try:
                            with sr.AudioFile(chunk_file.name) as source:
                                audio_data = self.recognizer.record(source)
                                text = self.recognizer.recognize_google(audio_data)
                                transcript_parts.append(text)
                        except Exception as e:
                            print(f"Error transcribing chunk {i}: {str(e)}")
                        finally:
                            os.unlink(chunk_file.name)
                
                if transcript_parts:
                    full_transcript = ' '.join(transcript_parts)
                    return self._clean_transcript(full_transcript)
                
                return None
                
            finally:
                # Clean up downloaded audio file
                if os.path.exists(audio_path):
                    os.unlink(audio_path)
                    
        except Exception as e:
            print(f"Audio download and transcription error: {str(e)}")
            return None
    
    def _scrape_captions(self, url: str) -> Optional[str]:
        """
        Scrape captions from YouTube page (fallback method)
        
        Args:
            url (str): YouTube video URL
            
        Returns:
            str: Caption text
        """
        try:
            # This is a simplified approach - in practice, you might need more sophisticated scraping
            response = requests.get(url)
            
            if response.status_code == 200:
                # Look for caption data in the page source
                caption_patterns = [
                    r'"captions":\s*\{[^}]*"text":\s*"([^"]*)"',
                    r'captionTracks":\s*\[[^\]]*"baseUrl":"([^"]*)"',
                ]
                
                for pattern in caption_patterns:
                    matches = re.findall(pattern, response.text)
                    if matches:
                        # This is a simplified extraction - real implementation would need to handle the caption format
                        return " ".join(matches)
            
            return None
            
        except Exception as e:
            print(f"Caption scraping error: {str(e)}")
            return None
    
    def _clean_transcript(self, text: str) -> str:
        """
        Clean and format transcript text
        
        Args:
            text (str): Raw transcript text
            
        Returns:
            str: Cleaned transcript
        """
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove common transcription artifacts
        text = re.sub(r'\[.*?\]', '', text)  # Remove timestamps in brackets
        text = re.sub(r'\(.*?\)', '', text)  # Remove parenthetical notes
        
        # Clean up punctuation
        text = re.sub(r'\s+([.,!?])', r'\1', text)
        
        # Remove multiple spaces
        text = re.sub(r' +', ' ', text)
        
        return text.strip()
    
    def get_video_info(self, url: str) -> Dict[str, Any]:
        """
        Get basic information about the YouTube video
        
        Args:
            url (str): YouTube video URL
            
        Returns:
            dict: Video information
        """
        try:
            yt = YouTube(url)
            
            info = {
                'title': yt.title,
                'author': yt.author,
                'length': yt.length,
                'views': yt.views,
                'description': yt.description[:500] + '...' if len(yt.description) > 500 else yt.description,
                'publish_date': str(yt.publish_date) if yt.publish_date else 'Unknown',
                'video_id': self.get_video_id(url)
            }
            
            return info
            
        except Exception as e:
            raise Exception(f"Error getting video info: {str(e)}")
    
    def check_transcript_availability(self, url: str) -> Dict[str, Any]:
        """
        Check if transcript is available for the video
        
        Args:
            url (str): YouTube video URL
            
        Returns:
            dict: Availability information
        """
        video_id = self.get_video_id(url)
        
        availability = {
            'has_transcript_api': False,
            'has_manual_captions': False,
            'has_auto_captions': False,
            'available_languages': []
        }
        
        if YOUTUBE_TRANSCRIPT_AVAILABLE:
            try:
                # Check available transcripts
                transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
                
                for transcript in transcript_list:
                    availability['available_languages'].append(transcript.language_code)
                    
                    if transcript.is_generated:
                        availability['has_auto_captions'] = True
                    else:
                        availability['has_manual_captions'] = True
                
                availability['has_transcript_api'] = len(availability['available_languages']) > 0
                
            except Exception:
                # Transcript API not available
                pass
        else:
            print("YouTube Transcript API not available for availability check")
        
        return availability
