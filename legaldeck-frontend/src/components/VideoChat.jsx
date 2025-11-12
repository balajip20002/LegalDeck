import { useEffect, useRef, useState } from 'react';
import { useParams } from 'react-router-dom';
import { FiVideo, FiVideoOff, FiPhone, FiMic, FiMicOff } from 'react-icons/fi';

const VideoChat = () => {
  const { roomToken } = useParams();
  const localVideoRef = useRef(null);
  const remoteVideoRef = useRef(null);
  const [localStream, setLocalStream] = useState(null);
  const [remoteStream, setRemoteStream] = useState(null);
  const [isVideoOn, setIsVideoOn] = useState(true);
  const [isAudioOn, setIsAudioOn] = useState(true);
  const [isConnected, setIsConnected] = useState(false);
  const peerConnectionRef = useRef(null);
  const wsRef = useRef(null);

  useEffect(() => {
    initializeWebRTC();
    return () => {
      cleanup();
    };
  }, []);

  const initializeWebRTC = async () => {
    try {
      // Get user media
      const stream = await navigator.mediaDevices.getUserMedia({
        video: true,
        audio: true,
      });
      setLocalStream(stream);
      if (localVideoRef.current) {
        localVideoRef.current.srcObject = stream;
      }

      // Connect to WebSocket signaling server
      const wsProtocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
      wsRef.current = new WebSocket(`${wsProtocol}//localhost:8000/ws/video-chat/${roomToken}/`);

      wsRef.current.onopen = () => {
        setIsConnected(true);
        setupPeerConnection();
      };

      wsRef.current.onmessage = async (event) => {
        const data = JSON.parse(event.data);
        
        if (data.type === 'offer') {
          if (peerConnectionRef.current) {
            await peerConnectionRef.current.setRemoteDescription(
              new RTCSessionDescription(data.offer)
            );
            const answer = await peerConnectionRef.current.createAnswer();
            await peerConnectionRef.current.setLocalDescription(answer);
            wsRef.current.send(JSON.stringify({
              type: 'answer',
              answer: answer,
              sender: 'user',
            }));
          }
        } else if (data.type === 'answer') {
          if (peerConnectionRef.current) {
            await peerConnectionRef.current.setRemoteDescription(
              new RTCSessionDescription(data.answer)
            );
          }
        } else if (data.type === 'ice-candidate') {
          if (peerConnectionRef.current && data.candidate) {
            await peerConnectionRef.current.addIceCandidate(
              new RTCIceCandidate(data.candidate)
            );
          }
        }
      };

      wsRef.current.onerror = (error) => {
        console.error('WebSocket error:', error);
      };

      wsRef.current.onclose = () => {
        setIsConnected(false);
      };
    } catch (err) {
      console.error('Error initializing WebRTC:', err);
    }
  };

  const setupPeerConnection = () => {
    const configuration = {
      iceServers: [
        { urls: 'stun:stun.l.google.com:19302' },
      ],
    };

    peerConnectionRef.current = new RTCPeerConnection(configuration);

    // Add local stream tracks
    if (localStream) {
      localStream.getTracks().forEach((track) => {
        peerConnectionRef.current.addTrack(track, localStream);
      });
    }

    // Handle remote stream
    peerConnectionRef.current.ontrack = (event) => {
      setRemoteStream(event.streams[0]);
      if (remoteVideoRef.current) {
        remoteVideoRef.current.srcObject = event.streams[0];
      }
    };

    // Handle ICE candidates
    peerConnectionRef.current.onicecandidate = (event) => {
      if (event.candidate && wsRef.current && wsRef.current.readyState === WebSocket.OPEN) {
        wsRef.current.send(JSON.stringify({
          type: 'ice-candidate',
          candidate: event.candidate,
          sender: 'user',
        }));
      }
    };

    // Create and send offer
    peerConnectionRef.current.createOffer().then((offer) => {
      peerConnectionRef.current.setLocalDescription(offer);
      if (wsRef.current && wsRef.current.readyState === WebSocket.OPEN) {
        wsRef.current.send(JSON.stringify({
          type: 'offer',
          offer: offer,
          sender: 'user',
        }));
      }
    });
  };

  const toggleVideo = () => {
    if (localStream) {
      localStream.getVideoTracks().forEach((track) => {
        track.enabled = !isVideoOn;
      });
      setIsVideoOn(!isVideoOn);
    }
  };

  const toggleAudio = () => {
    if (localStream) {
      localStream.getAudioTracks().forEach((track) => {
        track.enabled = !isAudioOn;
      });
      setIsAudioOn(!isAudioOn);
    }
  };

  const cleanup = () => {
    if (localStream) {
      localStream.getTracks().forEach((track) => track.stop());
    }
    if (peerConnectionRef.current) {
      peerConnectionRef.current.close();
    }
    if (wsRef.current) {
      wsRef.current.close();
    }
  };

  return (
    <div className="min-h-screen bg-gray-900 flex items-center justify-center p-4">
      <div className="w-full max-w-6xl">
        <div className="bg-gray-800 rounded-lg p-4 mb-4">
          <h2 className="text-white text-xl font-semibold mb-2">Video Consultation</h2>
          <p className="text-gray-400 text-sm">
            {isConnected ? 'Connected' : 'Connecting...'}
          </p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
          <div className="bg-gray-800 rounded-lg overflow-hidden">
            <video
              ref={localVideoRef}
              autoPlay
              muted
              className="w-full h-64 object-cover"
            />
            <div className="p-2 bg-gray-900 text-white text-sm">You</div>
          </div>
          <div className="bg-gray-800 rounded-lg overflow-hidden">
            <video
              ref={remoteVideoRef}
              autoPlay
              className="w-full h-64 object-cover"
            />
            <div className="p-2 bg-gray-900 text-white text-sm">Remote</div>
          </div>
        </div>
        <div className="flex justify-center space-x-4">
          <button
            onClick={toggleVideo}
            className={`p-4 rounded-full ${
              isVideoOn ? 'bg-gray-700 text-white' : 'bg-red-600 text-white'
            } hover:bg-gray-600 transition`}
          >
            {isVideoOn ? <FiVideo size={24} /> : <FiVideoOff size={24} />}
          </button>
          <button
            onClick={toggleAudio}
            className={`p-4 rounded-full ${
              isAudioOn ? 'bg-gray-700 text-white' : 'bg-red-600 text-white'
            } hover:bg-gray-600 transition`}
          >
            {isAudioOn ? <FiMic size={24} /> : <FiMicOff size={24} />}
          </button>
          <button
            onClick={cleanup}
            className="p-4 rounded-full bg-red-600 text-white hover:bg-red-700 transition"
          >
            <FiPhone size={24} />
          </button>
        </div>
      </div>
    </div>
  );
};

export default VideoChat;

