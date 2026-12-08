/**
 * Clean 3D UI Motion — After Effects ExtendScript Motion Library (ae_motion_lib.jsx)
 * Measured speed-graph presets & reusable builders from the 4 reference videos.
 * Compatible with ExtendScript (ES3) inside Adobe After Effects.
 */

var MotionLib = {};

/**
 * Validated Speed-Graph Presets [outInfluence, inInfluence]
 * Measured via Farneback Optical Flow on reference videos.
 */
MotionLib.CURVES = {
    snappyExpoOut:    [10, 88],  // Fast entrance, long silky settle (V1/V2/V4 UI)
    aggressiveSCurve: [82, 85],  // Zoom-through & scene transitions (V1 phone->glass)
    silkyCameraGlide: [72, 78],  // Mind-Map 3D pan & Bento pullback (V2/V3)
    elasticPop:       [15, 78],  // Use with 3rd keyframe overshoot 105% -> 100%
    whipOut:          [85, 0.1], // Fast whip acceleration into match-velocity cut
    explosiveWipe:    [15, 90]   // 6-8 frame shape wipe with 240deg shutter
};

/**
 * Apply Speed-Graph KeyframeEase to the last two keyframes (or specific pair k1, k2) of a property.
 */
MotionLib.applyCurve = function (prop, curveName, k1, k2) {
    var pair = MotionLib.CURVES[curveName] || MotionLib.CURVES.snappyExpoOut;
    var outInf = Math.max(0.1, Math.min(100, pair[0]));
    var inInf  = Math.max(0.1, Math.min(100, pair[1]));

    var idx1 = k1 || (prop.numKeys - 1);
    var idx2 = k2 || prop.numKeys;
    if (idx1 < 1 || idx2 < 2 || idx2 > prop.numKeys) return;

    var val = prop.keyValue(idx1);
    var dims = (val instanceof Array) ? val.length : 1;
    // Spatial properties (Position / AnchorPoint) take 1 KeyframeEase object in AE
    if (prop.propertyValueType === PropertyValueType.TwoD_SPATIAL ||
        prop.propertyValueType === PropertyValueType.ThreeD_SPATIAL) {
        dims = 1;
    }

    var easeOutArr = [];
    var easeInArr  = [];
    var easeZeroArr = [];
    for (var i = 0; i < dims; i++) {
        easeOutArr.push(new KeyframeEase(0, outInf));
        easeInArr.push(new KeyframeEase(0, inInf));
        easeZeroArr.push(new KeyframeEase(0, 0.1));
    }

    prop.setTemporalEaseAtKey(idx1, easeZeroArr, easeOutArr);
    prop.setTemporalEaseAtKey(idx2, easeInArr, easeZeroArr);
};

/**
 * Enable high-craft motion blur on composition and all layers.
 */
MotionLib.enableMotionBlur = function (comp, shutterAngle) {
    comp.motionBlur = true;
    comp.shutterAngle = shutterAngle || 180;
    comp.shutterPhase = -90;
    comp.motionBlurSamplesPerFrame = 16;
    for (var i = 1; i <= comp.numLayers; i++) {
        var lyr = comp.layer(i);
        if (lyr.canSetEnabled && !lyr.nullLayer && !(lyr instanceof CameraLayer) && !(lyr instanceof LightLayer)) {
            lyr.motionBlur = true;
        }
    }
};

/**
 * Create a 3D Camera + Controller Null with subtle continuous drift (zero dead static frames).
 */
MotionLib.setup3DCameraDrift = function (comp, startZ, endZ, tiltDeg) {
    var cam = comp.layers.addCamera("Main_3D_Cam", [comp.width / 2, comp.height / 2]);
    var ctrl = comp.layers.addNull();
    ctrl.name = "Cam_Rig_Null";
    ctrl.threeDLayer = true;
    ctrl.property("Transform").property("Position").setValue([comp.width / 2, comp.height / 2, 0]);
    cam.parent = ctrl;

    // Enable subtle Depth of Field
    var camOpt = cam.property("Camera Options");
    camOpt.property("Depth of Field").setValue(1);
    camOpt.property("Aperture").setValue(38);
    camOpt.property("Blur Level").setValue(100);

    var pos = ctrl.property("Transform").property("Position");
    pos.setValueAtTime(0, [comp.width / 2, comp.height / 2, startZ || 0]);
    pos.setValueAtTime(comp.duration, [comp.width / 2, comp.height / 2, endZ || -65]);

    if (tiltDeg) {
        var rz = ctrl.property("Transform").property("Z Rotation");
        rz.setValueAtTime(0, -tiltDeg);
        rz.setValueAtTime(comp.duration, tiltDeg);
    }

    return { camera: cam, rig: ctrl };
};

/**
 * Animate an Elastic Pop entrance (0% -> 105% -> 100%) on Scale.
 */
MotionLib.animateElasticPop = function (layer, tStart, dur) {
    var sc = layer.property("Transform").property("Scale");
    var tMid = tStart + dur * 0.65;
    var tEnd = tStart + dur;
    var is3D = layer.threeDLayer;

    sc.setValueAtTime(tStart, is3D ? [0, 0, 0] : [0, 0]);
    sc.setValueAtTime(tMid,   is3D ? [105, 105, 105] : [105, 105]);
    sc.setValueAtTime(tEnd,   is3D ? [100, 100, 100] : [100, 100]);

    MotionLib.applyCurve(sc, "snappyExpoOut", sc.numKeys - 2, sc.numKeys - 1);
    MotionLib.applyCurve(sc, "silkyCameraGlide", sc.numKeys - 1, sc.numKeys);
};

/**
 * Create a Liquid Glass Rounded Pill (V1 NatDemy signature) with specular stroke & soft shadow.
 */
MotionLib.createLiquidGlassPill = function (comp, name, width, height, radius, strokeHexRGB, fillAlpha) {
    var shape = comp.layers.addShape();
    shape.name = name || "LiquidGlass_Pill";
    var grp = shape.property("Contents").addProperty("ADBE Vector Group");
    var rect = grp.property("Contents").addProperty("ADBE Vector Shape - Rect");
    rect.property("Size").setValue([width, height]);
    rect.property("Roundness").setValue(radius || (height / 2));

    var fill = grp.property("Contents").addProperty("ADBE Vector Graphic - Fill");
    fill.property("Color").setValue([1, 1, 1]);
    fill.property("Opacity").setValue(fillAlpha || 18);

    var stroke = grp.property("Contents").addProperty("ADBE Vector Graphic - Stroke");
    stroke.property("Color").setValue(strokeHexRGB || [0.92, 0.90, 1.0]);
    stroke.property("Stroke Width").setValue(2.5);
    stroke.property("Opacity").setValue(65);

    var ds = shape.property("Effects").addProperty("ADBE Drop Shadow");
    ds.property("Opacity").setValue(95); // out of 255 (~37%)
    ds.property("Direction").setValue(180);
    ds.property("Distance").setValue(18);
    ds.property("Softness").setValue(42);

    return shape;
};

/**
 * Create an animated Trim Paths Bezier Connector (V2 Mind-Map / V3 AAPL Chart).
 */
MotionLib.createTrimPathConnector = function (comp, name, vertices, strokeRGB, strokeW, tStart, dur) {
    var shape = comp.layers.addShape();
    shape.name = name || "Connector_Line";
    var grp = shape.property("Contents").addProperty("ADBE Vector Group");
    var pathProp = grp.property("Contents").addProperty("ADBE Vector Shape - Group").property("Path");

    var myShape = new Shape();
    myShape.vertices = vertices;
    myShape.closed = false;
    pathProp.setValue(myShape);

    var stroke = grp.property("Contents").addProperty("ADBE Vector Graphic - Stroke");
    stroke.property("Color").setValue(strokeRGB || [0.114, 0.388, 0.949]); // #1D63F2
    stroke.property("Stroke Width").setValue(strokeW || 5);
    stroke.property("Line Cap").setValue(2); // Round Cap

    var trim = grp.property("Contents").addProperty("ADBE Vector Filter - Trim");
    var endProp = trim.property("End");
    endProp.setValueAtTime(tStart, 0);
    endProp.setValueAtTime(tStart + dur, 100);
    MotionLib.applyCurve(endProp, "silkyCameraGlide");

    return shape;
};

/**
 * Apply V4 Echo / Ghosting Trail effect to a moving icon or UI card.
 */
MotionLib.addEchoTrail = function (layer, numEchoes, echoTimeSec, decay) {
    var fx = layer.property("Effects").addProperty("ADBE Echo");
    fx.property("Echo Time (seconds)").setValue(echoTimeSec || -0.016);
    fx.property("Number Of Echoes").setValue(numEchoes || 7);
    fx.property("Starting Intensity").setValue(0.85);
    fx.property("Decay").setValue(decay || 0.72);
    fx.property("Echo Operator").setValue(7); // Composite in Back
    return fx;
};
