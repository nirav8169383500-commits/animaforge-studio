import React from 'react';
import { AbsoluteFill, Audio, interpolate, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { Canvas, useFrame } from '@react-three/fiber';
import { useRef } from 'react';
import * as THREE from 'three';

function RotatingCube() {
  const meshRef = useRef<THREE.Mesh>(null!);
  useFrame((state, delta) => {
    meshRef.current.rotation.x += delta * 0.8;
    meshRef.current.rotation.y += delta * 1.2;
  });
  return (
    <mesh ref={meshRef}>
      <boxGeometry args={[2.2, 2.2, 2.2]} />
      <meshStandardMaterial color="#6366f1" roughness={0.3} metalness={0.8} />
    </mesh>
  );
}

export const ShortsComposition: React.FC<{
  title?: string;
  captions?: Array<{ word: string; start: number; end: number }>;
}> = ({ title = "DSA & Coding Mastery", captions = [] }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const currentTime = frame / fps;

  // Find active caption word
  const activeCaption = captions.find(
    (c) => currentTime >= c.start && currentTime <= c.end
  )?.word || "";

  const titleOpacity = interpolate(frame, [0, 20], [0, 1], {
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill style={{ backgroundColor: '#0f172a', fontFamily: 'Inter, sans-serif', color: 'white' }}>
      {/* Background B-roll / Gameplay placeholder or video */}
      <AbsoluteFill style={{ opacity: 0.25 }}>
        <div style={{ width: '100%', height: '100%', background: 'linear-gradient(135deg, #1e1b4b 0%, #0f172a 100%)' }} />
      </AbsoluteFill>

      {/* 20% Lightweight-3D Canvas top area */}
      <div style={{ position: 'absolute', top: '100px', width: '100%', height: '400px' }}>
        <Canvas camera={{ position: [0, 0, 5] }}>
          <ambientLight intensity={1.5} />
          <pointLight position={[10, 10, 10]} />
          <RotatingCube />
        </Canvas>
      </div>

      {/* 80% Pro-2D UI Content */}
      <AbsoluteFill style={{ display: 'flex', flexDirection: 'column', justifyContent: 'flex-end', padding: '80px 60px', alignItems: 'center', textAlign: 'center' }}>
        {/* Title Header */}
        <div style={{ opacity: titleOpacity, fontSize: '48px', fontWeight: 800, color: '#38bdf8', marginBottom: '40px', textShadow: '0 4px 20px rgba(56, 189, 248, 0.4)' }}>
          {title}
        </div>

        {/* Dynamic Word-Level Captions Box */}
        <div style={{ background: 'rgba(15, 23, 42, 0.85)', backdropFilter: 'blur(12px)', padding: '30px 50px', borderRadius: '24px', border: '2px solid rgba(56, 189, 248, 0.3)', minHeight: '120px', display: 'flex', alignItems: 'center', justifyContent: 'center', width: '100%', maxWidth: '900px', boxShadow: '0 20px 40px rgba(0,0,0,0.6)' }}>
          <span style={{ fontSize: '64px', fontWeight: 900, color: '#f8fafc', letterSpacing: '-1px' }}>
            {activeCaption}
          </span>
        </div>
      </AbsoluteFill>

      {/* Audio Narration */}
      <Audio src={staticFile('narration.mp3')} />
    </AbsoluteFill>
  );
};
