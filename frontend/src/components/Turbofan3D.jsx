import React, { useEffect, useRef, useState } from 'react';
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { RotateCw, Maximize2, Eye, AlertCircle, CheckCircle, Info, Sparkles } from 'lucide-react';

// Hotspot definitions mapped along longitudinal engine axis (X: -4 to +4)
const HOTSPOT_CONFIGS = [
  {
    id: 'temperature',
    name: 'Temperature Sensors (T24, T30)',
    group: 'temperature',
    pos: [-1.2, 1.4, 0.4],
    purpose: 'Engine temperature; detects compressor & combustor overheating',
    sensorKey: 'sensor_3',
    unit: '°R',
    normalRange: '1580 - 1595 °R'
  },
  {
    id: 'exhaust_temperature',
    name: 'Exhaust Temperature (EGT / T50)',
    group: 'exhaust_temperature',
    pos: [2.8, 1.2, 0.3],
    purpose: 'Exhaust gas temperature; detects turbine blade thermal degradation',
    sensorKey: 'sensor_4',
    unit: '°R',
    normalRange: '1390 - 1410 °R'
  },
  {
    id: 'pressure',
    name: 'Pressure Sensors (P15, P30, Ps30)',
    group: 'pressure',
    pos: [-0.4, 1.35, -0.6],
    purpose: 'Internal pressures; detects compressor stall & pressure ratio drop',
    sensorKey: 'sensor_11',
    unit: 'psia',
    normalRange: '47.0 - 47.4 psia'
  },
  {
    id: 'rpm',
    name: 'Spool RPM Sensors (Nf & Nc)',
    group: 'rpm',
    pos: [-2.2, 0.9, 0.8],
    purpose: 'Rotational spool speed; monitors aerodynamic surging & shaft vibration',
    sensorKey: 'sensor_9',
    unit: 'rpm',
    normalRange: '9040 - 9065 rpm'
  },
  {
    id: 'fuel_flow',
    name: 'Fuel Flow & Metering (phi, W31)',
    group: 'fuel_flow',
    pos: [0.8, 1.25, 0.5],
    purpose: 'Fuel-to-pressure ratio; monitors combustor thermal efficiency',
    sensorKey: 'sensor_12',
    unit: 'pps/psi',
    normalRange: '520 - 523 pps/psi'
  },
  {
    id: 'vibration',
    name: 'Vibration Monitoring',
    group: 'vibration',
    pos: [1.6, 1.35, -0.7],
    purpose: 'High-frequency vibration; detects mechanical damage and imbalance',
    sensorKey: null,
    unit: 'mm/s',
    normalRange: 'N/A'
  },
  {
    id: 'oil_temperature',
    name: 'Lube Oil Temperature',
    group: 'oil_temperature',
    pos: [0.2, -1.35, 0.6],
    purpose: 'Lubrication oil temp; identifies bearing friction & thermal breakdown',
    sensorKey: null,
    unit: '°C',
    normalRange: 'N/A'
  },
  {
    id: 'oil_pressure',
    name: 'Lube Oil Pressure',
    group: 'oil_pressure',
    pos: [-0.8, -1.35, -0.5],
    purpose: 'Oil pump & scavenge pressure; identifies lubrication leaks',
    sensorKey: null,
    unit: 'psi',
    normalRange: 'N/A'
  }
];

export default function Turbofan3D({
  sensorValues = {},
  sensorMap = {},
  status = 'Normal',
  failureProb = 12.0,
  theme = 'dark',
  onSelectHotspot = null
}) {
  const mountRef = useRef(null);
  const [selectedHotspot, setSelectedHotspot] = useState(null);
  const [hoveredHotspot, setHoveredHotspot] = useState(null);
  const [autoRotate, setAutoRotate] = useState(true);
  const [webglSupported, setWebglSupported] = useState(true);
  const [viewMode2D, setViewMode2D] = useState(false);
  const [showLabels, setShowLabels] = useState(true);

  // References to 3D controls and scene objects
  const controlsRef = useRef(null);
  const fanBladesRef = useRef(null);
  const sceneRef = useRef(null);
  const cameraRef = useRef(null);
  const rendererRef = useRef(null);
  const hotspotMeshesRef = useRef([]);
  const labelsGroupRef = useRef(null);

  // Check WebGL availability
  useEffect(() => {
    try {
      const canvas = document.createElement('canvas');
      const gl = canvas.getContext('webgl') || canvas.getContext('experimental-webgl');
      if (!gl) setWebglSupported(false);
    } catch (e) {
      setWebglSupported(false);
    }
  }, []);

  // Determine Hotspot Status & Color
  const getHotspotState = (spot) => {
    const isAvail = sensorMap[spot.group]?.available;
    if (!isAvail) {
      return {
        available: false,
        status: 'Not available in this dataset',
        color: '#64748b',
        pulse: false
      };
    }
    
    // Evaluate live sensor reading against threshold
    let spotStatus = status;
    let color = '#10b981'; // normal
    let pulse = false;

    if (spot.id === 'exhaust_temperature') {
      const val = sensorValues.sensor_4 || 1400;
      if (val > 1425) { spotStatus = 'Critical'; color = '#f43f5e'; pulse = true; }
      else if (val > 1410) { spotStatus = 'Warning'; color = '#f59e0b'; }
    } else if (spot.id === 'pressure') {
      const val = sensorValues.sensor_11 || 47.2;
      if (val > 47.8) { spotStatus = 'Critical'; color = '#f43f5e'; pulse = true; }
      else if (val > 47.5) { spotStatus = 'Warning'; color = '#f59e0b'; }
    } else if (spot.id === 'temperature') {
      const val = sensorValues.sensor_3 || 1585;
      if (val > 1600) { spotStatus = 'Critical'; color = '#f43f5e'; pulse = true; }
      else if (val > 1592) { spotStatus = 'Warning'; color = '#f59e0b'; }
    } else if (spot.id === 'rpm') {
      const val = sensorValues.sensor_9 || 9050;
      if (val > 9085) { spotStatus = 'Critical'; color = '#f43f5e'; pulse = true; }
      else if (val > 9065) { spotStatus = 'Warning'; color = '#f59e0b'; }
    } else {
      if (status === 'Critical') { color = '#f43f5e'; pulse = true; }
      else if (status === 'Warning') { color = '#f59e0b'; }
    }

    return {
      available: true,
      status: spotStatus,
      color,
      pulse
    };
  };

  // Smoothly toggle autoRotate without rebuilding the WebGL scene
  useEffect(() => {
    if (controlsRef.current) {
      controlsRef.current.autoRotate = autoRotate;
    }
  }, [autoRotate]);

  // Smoothly toggle 3D sensor part labels without rebuilding the WebGL scene
  useEffect(() => {
    if (labelsGroupRef.current) {
      labelsGroupRef.current.visible = showLabels;
    }
  }, [showLabels]);

  useEffect(() => {
    if (!mountRef.current || !webglSupported || viewMode2D) return;

    const width = mountRef.current.clientWidth;
    const height = mountRef.current.clientHeight || 560;

    // 1. Scene, Camera, Renderer with ACES Filmic Tone Mapping & Studio HDR Environment
    const scene = new THREE.Scene();
    sceneRef.current = scene;

    const isDark = theme === 'dark';
    scene.background = new THREE.Color(isDark ? 0x070b14 : 0xeff6ff);
    scene.fog = new THREE.FogExp2(isDark ? 0x070b14 : 0xeff6ff, 0.028);

    const camera = new THREE.PerspectiveCamera(38, width / height, 0.1, 100);
    camera.position.set(6.2, 2.8, 8.2);
    cameraRef.current = camera;

    const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
    renderer.setSize(width, height);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = isDark ? 1.25 : 1.08;
    rendererRef.current = renderer;

    const pmremGenerator = new THREE.PMREMGenerator(renderer);
    const roomEnv = new RoomEnvironment();
    const envRT = pmremGenerator.fromScene(roomEnv, 0.04);
    scene.environment = envRT.texture;

    mountRef.current.appendChild(renderer.domElement);

    // 2. Orbit Controls
    const controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.dampingFactor = 0.05;
    controls.maxDistance = 18;
    controls.minDistance = 3.5;
    controls.autoRotate = autoRotate;
    controls.autoRotateSpeed = 0.7;
    controlsRef.current = controls;

    // 3. Studio Hangar Lighting
    const ambientLight = new THREE.AmbientLight(isDark ? 0x93c5fd : 0xffffff, isDark ? 0.35 : 0.7);
    scene.add(ambientLight);

    const keyLight = new THREE.DirectionalLight(0xffffff, isDark ? 2.2 : 2.0);
    keyLight.position.set(8, 12, 10);
    keyLight.castShadow = true;
    scene.add(keyLight);

    const rimLight = new THREE.DirectionalLight(0x38bdf8, isDark ? 1.6 : 0.9);
    rimLight.position.set(-9, 5, -9);
    scene.add(rimLight);

    const underFill = new THREE.DirectionalLight(0xf59e0b, 0.45);
    underFill.position.set(2, -8, 4);
    scene.add(underFill);

    // Internal warm combustor glow
    const egtVal = sensorValues.sensor_4 || 1405;
    const heatFactor = Math.max(0.2, Math.min(1.5, (egtVal - 1380) / 55));
    const combustorGlowLight = new THREE.PointLight(0xff6b1a, 2.5 * heatFactor, 6.5);
    combustorGlowLight.position.set(0.7, 0, 0);
    scene.add(combustorGlowLight);

    // Subtle Hangar Reference Grid below engine
    const gridHelper = new THREE.GridHelper(22, 28, isDark ? 0x1e3a5f : 0x94a3b8, isDark ? 0x0f172a : 0xdbeafe);
    gridHelper.position.y = -2.45;
    gridHelper.material.transparent = true;
    gridHelper.material.opacity = isDark ? 0.35 : 0.45;
    scene.add(gridHelper);

    // 4. High-Detail Procedural Turbofan Engine Assembly
    const engineGroup = new THREE.Group();
    scene.add(engineGroup);

    // Machined Aerospace PBR Materials
    const titaniumMat = new THREE.MeshStandardMaterial({
      color: 0xb8c4d0,
      metalness: 0.92,
      roughness: 0.22
    });

    const chromeLipMat = new THREE.MeshStandardMaterial({
      color: 0xe2e8f0,
      metalness: 0.98,
      roughness: 0.08
    });

    const darkInconelMat = new THREE.MeshStandardMaterial({
      color: 0x263244,
      metalness: 0.88,
      roughness: 0.32
    });

    const compressorMat = new THREE.MeshStandardMaterial({
      color: 0x64748b,
      metalness: 0.90,
      roughness: 0.26
    });

    const combustorMat = new THREE.MeshStandardMaterial({
      color: 0x451a03,
      emissive: 0xea580c,
      emissiveIntensity: 0.65 * heatFactor,
      metalness: 0.75,
      roughness: 0.35
    });

    const turbineBladeMat = new THREE.MeshStandardMaterial({
      color: 0x3f2e2b,
      emissive: 0xdc2626,
      emissiveIntensity: 0.45 * heatFactor,
      metalness: 0.88,
      roughness: 0.28
    });

    // Central High-Pressure / Low-Pressure Concentric Shaft
    const shaftGeom = new THREE.CylinderGeometry(0.30, 0.30, 7.6, 36);
    shaftGeom.rotateZ(Math.PI / 2);
    const shaft = new THREE.Mesh(shaftGeom, darkInconelMat);
    engineGroup.add(shaft);

    // Rotating Fan Assembly (Front: X = -3.15)
    const fanGroup = new THREE.Group();
    fanGroup.position.set(-3.15, 0, 0);
    engineGroup.add(fanGroup);
    fanBladesRef.current = fanGroup;

    // Aerodynamic Ogive Spinner Cone (LatheGeometry)
    const spinnerPts = [];
    for (let i = 0; i <= 14; i++) {
      const t = i / 14;
      const r = 0.62 * Math.pow(t, 0.68);
      const y = -0.95 * (1 - t);
      spinnerPts.push(new THREE.Vector2(r, y));
    }
    const spinnerGeom = new THREE.LatheGeometry(spinnerPts, 40);
    spinnerGeom.rotateZ(Math.PI / 2);
    const spinnerMesh = new THREE.Mesh(spinnerGeom, new THREE.MeshStandardMaterial({
      color: 0x0f172a,
      metalness: 0.75,
      roughness: 0.22
    }));
    fanGroup.add(spinnerMesh);

    // White Spiral Stripe on Spinner Tip (authentic turbofan visual cue)
    const spiralPts = [];
    for (let i = 0; i <= 24; i++) {
      const t = i / 24;
      const angle = t * Math.PI * 2.5;
      const r = 0.05 + 0.48 * Math.pow(t, 0.68);
      const x = -0.92 * (1 - t);
      spiralPts.push(new THREE.Vector3(x, Math.sin(angle) * r, Math.cos(angle) * r));
    }
    const spiralCurve = new THREE.CatmullRomCurve3(spiralPts);
    const spiralGeom = new THREE.TubeGeometry(spiralCurve, 32, 0.022, 8, false);
    const spiralMesh = new THREE.Mesh(spiralGeom, new THREE.MeshBasicMaterial({ color: 0xf8fafc }));
    fanGroup.add(spiralMesh);

    // Hub Ring
    const hubRingGeom = new THREE.CylinderGeometry(0.64, 0.66, 0.48, 36);
    hubRingGeom.rotateZ(Math.PI / 2);
    fanGroup.add(new THREE.Mesh(hubRingGeom, darkInconelMat));

    // 22 Swept, Twisted Wide-Chord Titanium Fan Blades (ExtrudeGeometry)
    const bladeShape = new THREE.Shape();
    bladeShape.moveTo(0, 0);
    bladeShape.quadraticCurveTo(0.14, 0.55, 0.08, 1.18);
    bladeShape.lineTo(-0.12, 1.15);
    bladeShape.quadraticCurveTo(-0.08, 0.55, -0.09, 0);
    bladeShape.closePath();

    const fanBladeGeom = new THREE.ExtrudeGeometry(bladeShape, {
      depth: 0.026,
      bevelEnabled: true,
      bevelThickness: 0.008,
      bevelSize: 0.008,
      bevelSegments: 2
    });
    fanBladeGeom.translate(0, 0.58, -0.013);

    for (let i = 0; i < 22; i++) {
      const angle = (i / 22) * Math.PI * 2;
      const bladePivot = new THREE.Group();
      bladePivot.rotation.x = angle;

      const blade = new THREE.Mesh(fanBladeGeom, titaniumMat);
      blade.rotation.y = 0.42; // aerodynamic pitch twist
      blade.rotation.z = -0.06; // subtle forward sweep
      bladePivot.add(blade);
      fanGroup.add(bladePivot);
    }

    // Helper to build realistic multi-stage compressor/turbine blade disks
    const addAxialStage = (xPos, innerR, outerR, bladeCount, pitch, mat, width = 0.12) => {
      const drumGeom = new THREE.CylinderGeometry(innerR, innerR, width * 1.4, 32);
      drumGeom.rotateZ(Math.PI / 2);
      const drum = new THREE.Mesh(drumGeom, darkInconelMat);
      drum.position.set(xPos, 0, 0);
      engineGroup.add(drum);

      const bLen = outerR - innerR;
      const bGeom = new THREE.BoxGeometry(width, bLen, 0.024);
      for (let i = 0; i < bladeCount; i++) {
        const a = (i / bladeCount) * Math.PI * 2;
        const b = new THREE.Mesh(bGeom, mat);
        const rMid = innerR + bLen * 0.5;
        b.position.set(xPos, Math.sin(a) * rMid, Math.cos(a) * rMid);
        b.rotation.x = a;
        b.rotation.y = pitch;
        engineGroup.add(b);
      }
    };

    // Low-Pressure Compressor (LPC - 3 axial booster stages)
    [
      { x: -2.45, rIn: 0.55, rOut: 1.02, n: 28 },
      { x: -2.15, rIn: 0.54, rOut: 0.96, n: 30 },
      { x: -1.85, rIn: 0.52, rOut: 0.90, n: 32 },
    ].forEach((s) => addAxialStage(s.x, s.rIn, s.rOut, s.n, 0.35, compressorMat, 0.11));

    // High-Pressure Compressor (HPC - 6 dense axial stages)
    for (let i = 0; i < 6; i++) {
      const x = -1.35 + i * 0.24;
      const rOut = 0.86 - i * 0.032;
      addAxialStage(x, 0.44, rOut, 36 + i * 2, 0.38, titaniumMat, 0.09);
    }

    // Annular Combustor Chamber + Fuel Manifold Ring + 12 Fuel Nozzles
    const combOuterGeom = new THREE.CylinderGeometry(0.78, 0.78, 0.95, 36, 1, true, Math.PI * 0.2, Math.PI * 1.6);
    combOuterGeom.rotateZ(Math.PI / 2);
    const combOuter = new THREE.Mesh(combOuterGeom, darkInconelMat);
    combOuter.position.set(0.58, 0, 0);
    engineGroup.add(combOuter);

    const combCoreGeom = new THREE.CylinderGeometry(0.68, 0.68, 0.90, 36);
    combCoreGeom.rotateZ(Math.PI / 2);
    const combCore = new THREE.Mesh(combCoreGeom, combustorMat);
    combCore.position.set(0.58, 0, 0);
    engineGroup.add(combCore);

    // Fuel Manifold Ring & Injectors
    const manifoldGeom = new THREE.TorusGeometry(0.84, 0.032, 12, 48);
    manifoldGeom.rotateY(Math.PI / 2);
    const manifold = new THREE.Mesh(manifoldGeom, chromeLipMat);
    manifold.position.set(0.22, 0, 0);
    engineGroup.add(manifold);

    const nozzleGeom = new THREE.CylinderGeometry(0.025, 0.025, 0.18, 10);
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * Math.PI * 2;
      const inj = new THREE.Mesh(nozzleGeom, titaniumMat);
      inj.position.set(0.26, Math.sin(a) * 0.78, Math.cos(a) * 0.78);
      inj.rotation.x = a;
      engineGroup.add(inj);
    }

    // High-Pressure Turbine (HPT - 2 hot stages) & Low-Pressure Turbine (LPT - 4 stages)
    [
      { x: 1.30, rIn: 0.45, rOut: 0.78, n: 38 },
      { x: 1.56, rIn: 0.46, rOut: 0.83, n: 38 },
      { x: 1.88, rIn: 0.48, rOut: 0.90, n: 34 },
      { x: 2.15, rIn: 0.49, rOut: 0.96, n: 34 },
      { x: 2.42, rIn: 0.50, rOut: 1.02, n: 32 },
      { x: 2.68, rIn: 0.50, rOut: 1.08, n: 30 },
    ].forEach((s) => addAxialStage(s.x, s.rIn, s.rOut, s.n, -0.35, turbineBladeMat, 0.10));

    // Chevron Exhaust Nozzle & Tapered Exhaust Plug Cone
    const chevronCount = 14;
    const chevronGeom = new THREE.ConeGeometry(0.22, 0.55, 3);
    chevronGeom.rotateZ(-Math.PI / 2);
    for (let i = 0; i < chevronCount; i++) {
      const a = (i / chevronCount) * Math.PI * 2;
      const chev = new THREE.Mesh(chevronGeom, darkInconelMat);
      chev.position.set(3.05, Math.sin(a) * 1.02, Math.cos(a) * 1.02);
      chev.rotation.x = a;
      engineGroup.add(chev);
    }

    const tailConeGeom = new THREE.ConeGeometry(0.52, 1.45, 36);
    tailConeGeom.rotateZ(-Math.PI / 2);
    const tailCone = new THREE.Mesh(tailConeGeom, titaniumMat);
    tailCone.position.set(3.45, 0, 0);
    engineGroup.add(tailCone);

    // Sculpted Cutaway Outer Nacelle + Chrome Intake Lip + Flange Ribs
    const nacelleOuterMat = new THREE.MeshStandardMaterial({
      color: isDark ? 0x1e293b : 0xcbd5e1,
      metalness: 0.82,
      roughness: 0.24,
      side: THREE.DoubleSide,
      transparent: true,
      opacity: isDark ? 0.58 : 0.68
    });

    // Cutaway spans bottom & far side (revealing upper-front core stages)
    const nacelleGeom = new THREE.CylinderGeometry(1.88, 1.48, 5.9, 48, 1, true, Math.PI * 0.22, Math.PI * 1.38);
    nacelleGeom.rotateZ(Math.PI / 2);
    const nacelle = new THREE.Mesh(nacelleGeom, nacelleOuterMat);
    nacelle.position.set(-0.55, 0, 0);
    engineGroup.add(nacelle);

    // Polished Chrome Intake Lip Torus
    const intakeLipGeom = new THREE.TorusGeometry(1.88, 0.11, 20, 64);
    intakeLipGeom.rotateY(Math.PI / 2);
    const intakeLip = new THREE.Mesh(intakeLipGeom, chromeLipMat);
    intakeLip.position.set(-3.5, 0, 0);
    engineGroup.add(intakeLip);

    // Structural Bolted Flange Rings along Nacelle Cutaway
    [-3.1, -1.6, 0.0, 1.6, 2.4].forEach((fx) => {
      const t = (fx + 3.5) / 5.9;
      const rFlange = 1.88 - t * 0.40;
      const flangeGeom = new THREE.TorusGeometry(rFlange, 0.032, 10, 48, Math.PI * 1.38);
      flangeGeom.rotateY(Math.PI / 2);
      flangeGeom.rotateX(Math.PI * 0.22);
      const flange = new THREE.Mesh(flangeGeom, titaniumMat);
      flange.position.set(fx, 0, 0);
      engineGroup.add(flange);
    });

    // Subtle Aerodynamic Airflow Stream Particles (Intake -> Bypass / Exhaust)
    const particleCount = 140;
    const pPositions = new Float32Array(particleCount * 3);
    const pColors = new Float32Array(particleCount * 3);
    const pMeta = [];
    for (let i = 0; i < particleCount; i++) {
      const isExhaust = i % 3 === 0;
      const x = -4.2 + Math.random() * 8.4;
      const angle = Math.random() * Math.PI * 2;
      const radius = isExhaust ? 0.35 + Math.random() * 0.55 : 1.15 + Math.random() * 0.55;
      pPositions[i * 3] = x;
      pPositions[i * 3 + 1] = Math.sin(angle) * radius;
      pPositions[i * 3 + 2] = Math.cos(angle) * radius;
      if (isExhaust && x > 0.5) {
        pColors[i * 3] = 1.0; pColors[i * 3 + 1] = 0.45; pColors[i * 3 + 2] = 0.15;
      } else {
        pColors[i * 3] = 0.22; pColors[i * 3 + 1] = 0.74; pColors[i * 3 + 2] = 0.97;
      }
      pMeta.push({ radius, angle, speed: 0.05 + Math.random() * 0.05, isExhaust });
    }
    const particleGeom = new THREE.BufferGeometry();
    particleGeom.setAttribute('position', new THREE.BufferAttribute(pPositions, 3));
    particleGeom.setAttribute('color', new THREE.BufferAttribute(pColors, 3));
    const particleMat = new THREE.PointsMaterial({
      size: 0.055,
      vertexColors: true,
      transparent: true,
      opacity: 0.55
    });
    const airflowParticles = new THREE.Points(particleGeom, particleMat);
    engineGroup.add(airflowParticles);

    // 5. Build Sensor Hotspot Markers
    const hotspots = [];
    hotspotMeshesRef.current = [];

    HOTSPOT_CONFIGS.forEach((spot) => {
      const state = getHotspotState(spot);
      const spotGroup = new THREE.Group();
      spotGroup.position.set(...spot.pos);

      // Inner Core Sphere
      const sphereGeom = new THREE.SphereGeometry(0.14, 16, 16);
      const sphereMat = new THREE.MeshStandardMaterial({
        color: new THREE.Color(state.color),
        emissive: new THREE.Color(state.color),
        emissiveIntensity: state.available ? 0.8 : 0.1,
        roughness: 0.2
      });
      const sphere = new THREE.Mesh(sphereGeom, sphereMat);
      sphere.userData = { spot, state };
      spotGroup.add(sphere);

      // Outer Halo Ring
      const ringGeom = new THREE.RingGeometry(0.18, 0.26, 24);
      const ringMat = new THREE.MeshBasicMaterial({
        color: new THREE.Color(state.color),
        side: THREE.DoubleSide,
        transparent: true,
        opacity: state.available ? 0.75 : 0.25
      });
      const ring = new THREE.Mesh(ringGeom, ringMat);
      ring.lookAt(camera.position);
      spotGroup.add(ring);

      engineGroup.add(spotGroup);
      hotspots.push({ group: spotGroup, sphere, ring, spot, state });
      hotspotMeshesRef.current.push(sphere);
    });

    // 5b. 3D Part & Sensor Callout Labels (showing where RUL & Failure values are measured)
    const labelsGroup = new THREE.Group();
    labelsGroup.visible = showLabels;
    labelsGroupRef.current = labelsGroup;
    engineGroup.add(labelsGroup);

    const labelTextures = [];
    const createSensorLabelSprite = (partName, sensorsLine, usageLine, accentHex) => {
      const canvas = document.createElement('canvas');
      canvas.width = 512;
      canvas.height = 168;
      const ctx = canvas.getContext('2d');

      // Rounded pill background
      const r = 18;
      ctx.fillStyle = isDark ? 'rgba(10, 18, 36, 0.90)' : 'rgba(255, 255, 255, 0.94)';
      ctx.beginPath();
      ctx.moveTo(r, 4);
      ctx.lineTo(508 - r, 4);
      ctx.quadraticCurveTo(508, 4, 508, 4 + r);
      ctx.lineTo(508, 164 - r);
      ctx.quadraticCurveTo(508, 164, 508 - r, 164);
      ctx.lineTo(r, 164);
      ctx.quadraticCurveTo(4, 164, 4, 164 - r);
      ctx.lineTo(4, 4 + r);
      ctx.quadraticCurveTo(4, 4, r, 4);
      ctx.closePath();
      ctx.fill();

      ctx.strokeStyle = accentHex;
      ctx.lineWidth = 4;
      ctx.stroke();

      // Left accent bar
      ctx.fillStyle = accentHex;
      ctx.fillRect(18, 22, 10, 124);

      // Part Title
      ctx.fillStyle = isDark ? '#f8fafc' : '#0f172a';
      ctx.font = 'bold 30px system-ui, -apple-system, sans-serif';
      ctx.fillText(partName, 42, 54);

      // Sensor names line
      ctx.fillStyle = accentHex;
      ctx.font = 'bold 26px ui-monospace, SFMono-Regular, monospace';
      ctx.fillText(sensorsLine, 42, 96);

      // Predictor usage line
      ctx.fillStyle = isDark ? '#94a3b8' : '#475569';
      ctx.font = '600 22px system-ui, -apple-system, sans-serif';
      ctx.fillText(usageLine, 42, 134);

      const tex = new THREE.CanvasTexture(canvas);
      tex.needsUpdate = true;
      labelTextures.push(tex);
      const spriteMat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false });
      const sprite = new THREE.Sprite(spriteMat);
      sprite.scale.set(1.95, 0.64, 1);
      return sprite;
    };

    const PART_LABELS = [
      {
        part: 'FAN & INTAKE',
        sensors: 'N1 (Nf, NRf)',
        usage: 'Used in: RUL 1 & RUL 2',
        anchor: [-3.15, 1.32, 0.15],
        labelPos: [-3.30, 2.35, 0.20],
        color: '#0ea5e9',
      },
      {
        part: 'LPC STAGE',
        sensors: 'T24 · P15',
        usage: 'Used in: RUL + Failure',
        anchor: [-2.15, -0.92, 0.15],
        labelPos: [-2.25, -2.05, 0.20],
        color: '#14b8a6',
      },
      {
        part: 'HPC CORE',
        sensors: 'T30 · P30 · Ps30 · N2 (Nc)',
        usage: 'Used in: RUL + Failure',
        anchor: [-0.70, 0.85, 0.20],
        labelPos: [-0.75, 2.25, 0.25],
        color: '#38bdf8',
      },
      {
        part: 'COMBUSTOR',
        sensors: 'phi (Fuel Flow)',
        usage: 'Used in: RUL + Failure',
        anchor: [0.58, -0.78, 0.15],
        labelPos: [0.58, -2.05, 0.20],
        color: '#f59e0b',
      },
      {
        part: 'HPT STAGE',
        sensors: 'htBleed (Enthalpy)',
        usage: 'Used in: RUL 1 & Failure',
        anchor: [1.45, 0.80, 0.15],
        labelPos: [1.45, 2.25, 0.20],
        color: '#10b981',
      },
      {
        part: 'LPT & EXHAUST',
        sensors: 'T50 (EGT) · epr',
        usage: 'Used in: RUL + Failure',
        anchor: [2.55, -0.95, 0.15],
        labelPos: [2.75, -2.05, 0.20],
        color: '#f43f5e',
      },
    ];

    PART_LABELS.forEach((item) => {
      const sprite = createSensorLabelSprite(item.part, item.sensors, item.usage, item.color);
      sprite.position.set(...item.labelPos);
      sprite.renderOrder = 10;
      labelsGroup.add(sprite);

      // Anchor dot + crisp leader line
      const dotGeom = new THREE.SphereGeometry(0.06, 10, 10);
      const dotMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(item.color) });
      const dot = new THREE.Mesh(dotGeom, dotMat);
      dot.position.set(...item.anchor);
      labelsGroup.add(dot);

      const lineGeom = new THREE.BufferGeometry().setFromPoints([
        new THREE.Vector3(...item.anchor),
        new THREE.Vector3(...item.labelPos),
      ]);
      const lineMat = new THREE.LineBasicMaterial({
        color: new THREE.Color(item.color),
        transparent: true,
        opacity: 0.75,
      });
      labelsGroup.add(new THREE.Line(lineGeom, lineMat));
    });

    // 6. Raycasting for Mouse Interaction
    const raycaster = new THREE.Raycaster();
    const mouse = new THREE.Vector2();

    const handlePointerMove = (event) => {
      const rect = renderer.domElement.getBoundingClientRect();
      mouse.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
      mouse.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;

      raycaster.setFromCamera(mouse, camera);
      const intersects = raycaster.intersectObjects(hotspotMeshesRef.current);

      if (intersects.length > 0) {
        const hit = intersects[0].object.userData;
        setHoveredHotspot(hit.spot);
        renderer.domElement.style.cursor = 'pointer';
      } else {
        setHoveredHotspot(null);
        renderer.domElement.style.cursor = 'grab';
      }
    };

    const handleClick = (event) => {
      const rect = renderer.domElement.getBoundingClientRect();
      mouse.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
      mouse.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;

      raycaster.setFromCamera(mouse, camera);
      const intersects = raycaster.intersectObjects(hotspotMeshesRef.current);

      if (intersects.length > 0) {
        const hit = intersects[0].object.userData.spot;
        setSelectedHotspot(hit);
        if (onSelectHotspot) onSelectHotspot(hit);
      }
    };

    renderer.domElement.addEventListener('mousemove', handlePointerMove);
    renderer.domElement.addEventListener('click', handleClick);

    // 7. Animation Loop
    let animationFrameId;
    let clock = new THREE.Clock();

    const animate = () => {
      animationFrameId = requestAnimationFrame(animate);
      const elapsed = clock.getElapsedTime();

      // Blade Rotation linked to RPM
      if (fanBladesRef.current) {
        const rpm = sensorValues.sensor_9 || 9050;
        const spinSpeed = 0.05 + (rpm / 9000) * 0.08;
        fanBladesRef.current.rotation.x += spinSpeed;
      }

      // Animate aerodynamic airflow particles
      const posAttr = particleGeom.attributes.position;
      const colAttr = particleGeom.attributes.color;
      for (let i = 0; i < particleCount; i++) {
        let px = posAttr.getX(i) + pMeta[i].speed;
        if (px > 4.4) px = -4.2;
        posAttr.setX(i, px);
        if (pMeta[i].isExhaust && px > 0.5) {
          colAttr.setXYZ(i, 1.0, 0.45, 0.15);
        } else {
          colAttr.setXYZ(i, 0.22, 0.74, 0.97);
        }
      }
      posAttr.needsUpdate = true;
      colAttr.needsUpdate = true;

      // Subtle combustor flicker
      combustorGlowLight.intensity = 2.5 * heatFactor + Math.sin(elapsed * 9) * 0.25;

      // Hotspot Pulse & Billboarding
      hotspots.forEach(({ ring, state }) => {
        ring.lookAt(camera.position);
        if (state.pulse) {
          const s = 1.0 + Math.sin(elapsed * 6) * 0.3;
          ring.scale.set(s, s, s);
        }
      });

      controls.update();
      renderer.render(scene, camera);
    };

    animate();

    // Resize Handler
    const handleResize = () => {
      if (!mountRef.current) return;
      const w = mountRef.current.clientWidth;
      const h = mountRef.current.clientHeight || 560;
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      renderer.setSize(w, h);
    };

    window.addEventListener('resize', handleResize);

    return () => {
      window.removeEventListener('resize', handleResize);
      if (renderer.domElement) {
        renderer.domElement.removeEventListener('mousemove', handlePointerMove);
        renderer.domElement.removeEventListener('click', handleClick);
      }
      cancelAnimationFrame(animationFrameId);
      controls.dispose();
      labelTextures.forEach((t) => t.dispose());
      envRT.dispose();
      roomEnv.dispose();
      pmremGenerator.dispose();
      renderer.dispose();
      if (mountRef.current) {
        mountRef.current.innerHTML = '';
      }
    };
  }, [theme, webglSupported, viewMode2D, sensorValues, sensorMap, status]);

  const handleResetCamera = () => {
    if (controlsRef.current && cameraRef.current) {
      cameraRef.current.position.set(6.2, 2.8, 8.2);
      controlsRef.current.target.set(0, 0, 0);
      controlsRef.current.update();
    }
  };

  const activeSpot = selectedHotspot || hoveredHotspot;

  return (
    <div className="relative w-full h-[560px] rounded-2xl overflow-hidden aerospace-card border border-slate-700/60 shadow-2xl flex flex-col">
      {/* Top Overlay Controls Bar */}
      <div className="absolute top-3 left-3 right-3 z-20 flex items-center justify-between pointer-events-none">
        <div className="flex items-center space-x-2 pointer-events-auto">
          <div className="px-3 py-1 rounded-lg bg-slate-900/90 border border-slate-700 text-xs font-mono text-sky-400 flex items-center space-x-1.5 shadow">
            <span className="w-2 h-2 rounded-full bg-teal-400 animate-pulse" />
            <span>3D Engine Health Monitoring (EHM)</span>
          </div>
        </div>

        <div className="flex items-center space-x-1.5 pointer-events-auto bg-slate-900/90 p-1 rounded-xl border border-slate-700 shadow">
          <button
            onClick={() => setShowLabels(!showLabels)}
            className={`px-2.5 py-1 rounded-lg text-xs font-mono transition flex items-center space-x-1 ${showLabels ? 'bg-teal-500/20 text-teal-300 border border-teal-500/30' : 'text-slate-400 hover:text-white'}`}
            title="Toggle 3D Sensor Part Labels"
          >
            <Eye className="w-3.5 h-3.5" />
            <span>{showLabels ? 'Labels: On' : 'Labels: Off'}</span>
          </button>
          <button
            onClick={() => setAutoRotate(!autoRotate)}
            className={`p-1.5 rounded-lg text-xs transition ${autoRotate ? 'bg-sky-500/20 text-sky-400 border border-sky-500/30' : 'text-slate-400 hover:text-white'}`}
            title="Toggle Auto-Rotate"
          >
            <RotateCw className="w-4 h-4" />
          </button>
          <button
            onClick={handleResetCamera}
            className="p-1.5 rounded-lg text-xs text-slate-400 hover:text-white hover:bg-slate-800 transition"
            title="Reset Camera View"
          >
            <Maximize2 className="w-4 h-4" />
          </button>
          <button
            onClick={() => setViewMode2D(!viewMode2D)}
            className={`px-2.5 py-1 rounded-lg text-xs font-mono transition ${viewMode2D ? 'bg-teal-500/20 text-teal-300 border border-teal-500/30' : 'text-slate-400 hover:text-white'}`}
          >
            {viewMode2D ? '3D Mode' : '2D Cutaway'}
          </button>
        </div>
      </div>

      {/* 2D Cutaway SVG Fallback View */}
      {viewMode2D || !webglSupported ? (
        <div className="flex-1 flex flex-col items-center justify-center p-6 bg-slate-950/90 text-center relative">
          <div className="relative w-full max-w-xl">
            {/* SVG Procedural 2D Cutaway Turbofan Diagram */}
            <svg viewBox="0 0 800 320" className="w-full h-auto drop-shadow-xl">
              {/* Outer Nacelle Outline */}
              <path d="M 120 70 L 680 110 L 680 210 L 120 250 Z" fill="#1e293b" stroke="#38bdf8" strokeWidth="2" opacity="0.65" />
              {/* Core Engine Body */}
              <rect x="220" y="110" width="380" height="100" rx="8" fill="#0f172a" stroke="#64748b" strokeWidth="2" />
              {/* Nose Cone */}
              <polygon points="120,160 170,120 170,200" fill="#0284c7" />
              {/* Fan Stage */}
              <rect x="170" y="80" width="30" height="160" fill="#38bdf8" opacity="0.8" />
              {/* LPC / HPC Stages */}
              <rect x="220" y="115" width="90" height="90" fill="#334155" />
              <rect x="330" y="125" width="90" height="70" fill="#475569" />
              {/* Combustor */}
              <rect x="440" y="130" width="60" height="60" fill="#ea580c" opacity="0.75" />
              {/* Turbine Stages */}
              <rect x="520" y="125" width="80" height="70" fill="#dc2626" opacity="0.8" />
              {/* Exhaust Cone */}
              <polygon points="600,125 680,145 680,175 600,195" fill="#334155" />

              {/* 2D Sensor Hotspot Markers */}
              {HOTSPOT_CONFIGS.map((spot, i) => {
                const state = getHotspotState(spot);
                const xMap = [280, 620, 360, 190, 470, 540, 420, 310];
                const yMap = [95, 120, 105, 75, 115, 110, 225, 225];
                const x = xMap[i];
                const y = yMap[i];
                return (
                  <g key={spot.id} className="cursor-pointer" onClick={() => setSelectedHotspot(spot)}>
                    <circle cx={x} cy={y} r="12" fill={state.color} opacity="0.35" className={state.pulse ? 'animate-ping' : ''} />
                    <circle cx={x} cy={y} r="6" fill={state.color} stroke="#ffffff" strokeWidth="1.5" />
                    <text x={x} y={y - 14} textAnchor="middle" fill="#f8fafc" fontSize="10" fontFamily="monospace" fontWeight="bold">
                      {spot.group.toUpperCase().replace('_', ' ')}
                    </text>
                  </g>
                );
              })}
            </svg>
          </div>
          <p className="text-xs text-slate-400 mt-2 font-mono">
            Procedural 2D Cutaway View • Click hotspots to inspect sensor diagnostics
          </p>
        </div>
      ) : (
        /* 3D WebGL Canvas Container */
        <div ref={mountRef} className="flex-1 w-full h-full cursor-grab active:cursor-grabbing" />
      )}

      {/* Bottom Floating Hotspot Detail HUD Card */}
      {activeSpot && (
        <div className="absolute bottom-3 left-3 right-3 md:right-auto md:w-96 z-20 aerospace-card-glow p-4 rounded-xl border border-sky-500/40 animate-fadeIn backdrop-blur-md">
          <div className="flex items-start justify-between pb-2 border-b border-slate-700/60">
            <div>
              <div className="text-xs font-bold text-white flex items-center space-x-1.5">
                <Sparkles className="w-3.5 h-3.5 text-sky-400" />
                <span>{activeSpot.name}</span>
              </div>
              <p className="text-[10px] text-slate-400 font-mono mt-0.5">{activeSpot.purpose}</p>
            </div>
            <button
              onClick={() => setSelectedHotspot(null)}
              className="text-slate-400 hover:text-white text-xs font-bold px-1"
            >
              ×
            </button>
          </div>

          <div className="grid grid-cols-2 gap-2 pt-2.5 text-xs">
            <div>
              <span className="text-[10px] text-slate-400 uppercase font-mono">Telemetry Value</span>
              <div className="text-base font-bold font-mono text-white mt-0.5">
                {activeSpot.sensorKey && sensorValues[activeSpot.sensorKey] !== undefined ? (
                  <span>{sensorValues[activeSpot.sensorKey]} <span className="text-xs text-sky-400">{activeSpot.unit}</span></span>
                ) : (
                  <span className="text-slate-500 text-xs italic">Not Available</span>
                )}
              </div>
            </div>

            <div>
              <span className="text-[10px] text-slate-400 uppercase font-mono">Diagnostic State</span>
              <div className="mt-0.5">
                <span className={`px-2 py-0.5 rounded-full text-[10px] font-semibold border ${
                  getHotspotState(activeSpot).status === 'Critical' ? 'bg-rose-500/20 text-rose-400 border-rose-500/30' :
                  getHotspotState(activeSpot).status === 'Warning' ? 'bg-amber-500/20 text-amber-400 border-amber-500/30' :
                  getHotspotState(activeSpot).available ? 'bg-emerald-500/20 text-emerald-400 border-emerald-500/30' :
                  'bg-slate-800 text-slate-400 border-slate-700'
                }`}>
                  {getHotspotState(activeSpot).status}
                </span>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Bottom Right Legend */}
      <div className="absolute bottom-3 right-3 z-10 hidden sm:flex items-center space-x-3 bg-slate-900/85 px-3 py-1.5 rounded-lg border border-slate-800 text-[10px] font-mono text-slate-400">
        <span className="flex items-center space-x-1"><span className="w-2 h-2 rounded-full bg-emerald-400" /><span>Normal</span></span>
        <span className="flex items-center space-x-1"><span className="w-2 h-2 rounded-full bg-amber-400" /><span>Warning</span></span>
        <span className="flex items-center space-x-1"><span className="w-2 h-2 rounded-full bg-rose-400" /><span>Critical</span></span>
        <span className="flex items-center space-x-1"><span className="w-2 h-2 rounded-full bg-slate-500" /><span>Not in dataset</span></span>
      </div>
    </div>
  );
}
