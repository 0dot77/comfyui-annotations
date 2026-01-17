# QA Checklist - ComfyUI Annotations v1.0.0

This document provides a comprehensive QA checklist for testing the ComfyUI Annotations extension across different browsers, input methods, and edge cases.

## Browser Support Matrix

| Browser | Version | Status | Notes |
|---------|---------|--------|-------|
| Chrome | 90+ | ✅ Supported | Primary development browser |
| Edge | 90+ | ✅ Supported | Chromium-based |
| Firefox | 88+ | ✅ Supported | Full support |
| Safari | 14+ | ✅ Supported | Requires testing |
| Opera | 76+ | ✅ Supported | Chromium-based |

### Browser-Specific Features Used

- `PointerEvent` API (all modern browsers)
- `Path2D` for stroke caching (all modern browsers)
- `OffscreenCanvas` for layer caching (Chrome, Edge, Firefox; fallback for Safari)
- `ResizeObserver` (all modern browsers)
- `requestAnimationFrame` (all modern browsers)
- Canvas 2D context with `desynchronized` hint (Chrome, Edge; ignored by others)

---

## Functional Tests

### 1. Mode Toggle

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Toggle ON via keyboard | Press `A` key | Mode indicator shows "ANNOTATION: PEN", toolbar shows ON | |
| Toggle OFF via keyboard | Press `A` key again | Mode indicator disappears, toolbar shows OFF | |
| Toggle ON via toolbar | Click ON/OFF button | Annotation mode activates | |
| Toggle OFF via toolbar | Click ON/OFF button | Annotation mode deactivates | |
| Exit via Escape | Press `Escape` while ON | Annotation mode deactivates | |
| No toggle while typing | Focus input, press `A` | No mode change | |

### 2. Pen Tool

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Draw stroke | Click and drag | Smooth stroke appears | |
| Single click | Click without drag | No stroke created (min 2 points) | |
| Multiple strokes | Draw several strokes | All strokes visible | |
| Color change | Change color, draw | New stroke uses new color | |
| Size change | Change size, draw | New stroke uses new size | |
| Opacity change | Change opacity, draw | New stroke uses new opacity | |
| Color presets | Click preset colors | Color picker updates | |

### 3. Eraser Tool

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Switch to eraser | Press `E` or click button | Tool indicator shows "ERASER" | |
| Erase stroke | Drag over stroke | Entire stroke removed | |
| Eraser cursor | Move mouse | Blue circle follows cursor | |
| Size change | Adjust eraser size | Cursor circle updates | |
| No accidental erase | Move cursor without click | Strokes not affected | |
| Multiple stroke erase | Drag across multiple | All touched strokes removed | |

### 4. Undo/Redo

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Undo stroke | Draw, press Ctrl+Z | Stroke disappears | |
| Redo stroke | Undo, press Ctrl+Shift+Z | Stroke reappears | |
| Undo erase | Erase, press Ctrl+Z | Stroke reappears | |
| Undo clear all | Clear, press Ctrl+Z | All strokes reappear | |
| Redo alternative | Undo, press Ctrl+Y | Same as Ctrl+Shift+Z | |
| Button states | Check undo/redo buttons | Disabled when not available | |
| History limit | Draw 60+ strokes, undo all | Stops at history limit (50) | |

### 5. Toolbar UI

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Collapse toolbar | Press `T` or click toggle | Toolbar collapses to header only | |
| Expand toolbar | Press `T` or click toggle | Full toolbar visible | |
| Tool buttons | Click Pen/Eraser | Active tool highlighted | |
| Size slider | Drag size slider | Value updates, preview changes | |
| Opacity slider | Drag opacity slider | Value updates | |
| Clear button | Click Clear | All strokes removed | |
| Clear disabled | No strokes, check Clear | Button disabled | |

### 6. Persistence

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Save workflow | Draw strokes, save workflow | No errors | |
| Load workflow | Load saved workflow | Strokes restored | |
| New workflow | Create new workflow | Strokes cleared | |
| Export JSON | Export workflow | annotations in extra field | |
| Import JSON | Import workflow with annotations | Strokes restored | |

---

## Input Method Tests

### 7. Mouse Input

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Left click draw | Click and drag | Stroke created | |
| Right click | Right-click on canvas | No stroke, context menu | |
| Middle click | Middle-click on canvas | No stroke | |
| Scroll wheel | Scroll while in mode | Zoom works (pass-through issue?) | |

### 8. Touch Input (Touchscreen/Trackpad)

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Single finger draw | Touch and drag | Stroke created | |
| Two finger zoom | Pinch gesture | Zoom works (mode OFF) | |
| Two finger pan | Two finger drag | Pan works (mode OFF) | |
| Palm rejection | Rest palm while drawing | No accidental strokes | |
| Touch pressure | Vary pressure (if supported) | Consistent stroke width | |

### 9. Pen/Stylus Input

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Stylus draw | Draw with stylus | Smooth strokes | |
| Stylus hover | Hover without contact | Eraser cursor shows | |
| Stylus buttons | Use stylus buttons | No interference | |
| Pressure sensitivity | Vary pressure | (Future: pressure support) | |

---

## Edge Case Tests

### 10. Zoom/Pan Extremes

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Extreme zoom in | Zoom to 10x+ | Strokes render correctly | |
| Extreme zoom out | Zoom to 0.1x | Strokes render correctly | |
| Draw while zoomed | Zoom in, draw | Stroke position correct | |
| Pan while drawing | Pan mid-stroke | Stroke follows correctly | |
| Rapid zoom/pan | Quickly zoom and pan | No rendering glitches | |

### 11. Fast Strokes

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Very fast stroke | Draw very quickly | Smooth line, no gaps | |
| Rapid short strokes | Many quick strokes | All captured correctly | |
| Scribble test | Rapid scribbling | No crashes, reasonable capture | |

### 12. Pointer Capture

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Drag outside canvas | Start stroke, drag outside | Stroke continues | |
| Release outside | Release mouse outside canvas | Stroke completes | |
| Tab away mid-stroke | Start stroke, Alt+Tab | Stroke handles gracefully | |
| Browser blur | Click outside browser | Stroke completes or cancels | |

### 13. Resize/Layout

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Window resize | Resize browser window | Canvas resizes, strokes intact | |
| Sidebar toggle | Toggle ComfyUI sidebar | Canvas resizes correctly | |
| Fullscreen | Enter/exit fullscreen | Strokes render correctly | |
| DPI change | Change display scaling | Crisp rendering maintained | |

### 14. Node Interactions (Mode OFF)

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Drag node | Mode OFF, drag node | Node moves normally | |
| Connect nodes | Mode OFF, connect | Connection works | |
| Select multiple | Mode OFF, box select | Selection works | |
| Context menu | Mode OFF, right-click | Menu appears normally | |
| Double-click node | Mode OFF, double-click | Node opens normally | |

### 15. Performance

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| 100 strokes | Draw 100 strokes | Smooth rendering | |
| 500 strokes | Draw 500 strokes | Acceptable performance | |
| 1000+ strokes | Draw 1000+ strokes | No crashes, degrades gracefully | |
| Benchmark | Run performance.runBenchmark() | Results within expected range | |

---

## Error Handling Tests

### 16. Error Recovery

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Invalid workflow | Load corrupted workflow | Graceful handling, no crash | |
| Missing annotations | Load workflow without annotations | Empty canvas, no errors | |
| Console errors | Check console during usage | No unexpected errors | |

---

## Accessibility Tests

### 17. Keyboard Navigation

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| All shortcuts work | Test A, T, P, E, Escape | All function correctly | |
| Modifier keys | Test Ctrl, Cmd, Shift combos | Work on respective OS | |
| No conflicts | Check for ComfyUI conflicts | Shortcuts don't interfere | |

---

## Browser Compatibility Tests

### 18. Feature Detection

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Chrome compatibility | Run `comfyAnnotations.browser.printReport()` | All required features ✓ | |
| Firefox compatibility | Run `comfyAnnotations.browser.printReport()` | All required features ✓ | |
| Safari compatibility | Run `comfyAnnotations.browser.printReport()` | All required features ✓, fallbacks active | |
| Edge compatibility | Run `comfyAnnotations.browser.printReport()` | All required features ✓ | |
| Feature check | Run `comfyAnnotations.browser.getFeatures()` | Returns feature object | |
| OffscreenCanvas | Check `hasFeature('offscreenCanvas')` | true (Chrome/Firefox) or false (Safari) | |
| Coalesced events | Check `hasFeature('coalescedEvents')` | true (Chromium) or false (others) | |

### 19. Browser-Specific Behavior

| Test Case | Steps | Expected Result | Pass/Fail |
|-----------|-------|-----------------|-----------|
| Safari touch | Draw on Safari with trackpad | No palm rejection issues | |
| Safari pointer | Check pointer events work | All events captured | |
| Firefox strokes | Draw fast strokes in Firefox | Smooth even without coalesced events | |
| Edge rendering | Test in Edge browser | Identical to Chrome | |

---

## Debug Commands Reference

```javascript
// Check browser compatibility
comfyAnnotations.browser.printReport()

// Get specific feature availability
comfyAnnotations.browser.hasFeature('offscreenCanvas')
comfyAnnotations.browser.hasFeature('coalescedEvents')
comfyAnnotations.browser.hasFeature('desynchronizedCanvas')

// Get all features
comfyAnnotations.browser.getFeatures()

// Run performance benchmark
comfyAnnotations.performance.runBenchmark({ strokeCount: 100, pointsPerStroke: 50 })

// Get performance metrics
comfyAnnotations.performance.getMetrics()

// Toggle debug overlay
comfyAnnotations.debug.toggle()

// Run coordinate tests
comfyAnnotations.debug.runTests()
```

---

## Known Issues

1. **Issue**: [Description]
   - **Severity**: Low/Medium/High
   - **Workaround**: [If any]
   - **Status**: Open/Fixed

---

## Test Environment

- **OS**: [macOS/Windows/Linux]
- **Browser**: [Name and version]
- **ComfyUI Version**: [Version]
- **Display**: [Resolution, DPI]
- **Input Device**: [Mouse/Trackpad/Touch/Stylus]

---

## Sign-off

| Tester | Date | Browser | Result |
|--------|------|---------|--------|
| | | | |
