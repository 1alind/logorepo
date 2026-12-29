# SVG to PNG Converter

A lightweight, mobile-friendly tool for converting SVG files into high-resolution PNG images. It runs entirely in your browser. Your SVG is not uploaded to a server.

**Live website:** https://1alind.github.io/svg2png/

## Features

- Upload an SVG file by choosing it or dragging and dropping it.
- Paste SVG markup directly into the editor.
- Preview the SVG before exporting.
- Enter any whole-number PNG width and height from 1 px up to 30,720 px.
- Lock the aspect ratio to automatically update the other dimension when either width or height changes, or unlock it to set both dimensions independently.
- Show clearer validation and preview errors for malformed SVG markup, invalid viewBoxes, and unsupported SVG rendering.
- Export with a transparent, white, or custom-colour background.
- Download the generated PNG.
- Use tiled rendering and streaming compression to reduce peak memory use during large exports.
- Responsive layout for phones and desktop browsers.

## How to use

1. Open the [SVG to PNG Converter](https://1alind.github.io/svg2png/).
2. Upload an SVG file or paste SVG code.
3. Enter the output width and height. Keep **Lock aspect ratio** enabled to preserve the SVG proportions, or turn it off for custom proportions.
4. Select a background option.
5. Click **Convert to PNG**, then download the result.

## Important notes

- Conversion happens locally in your browser. Files are not sent to a server.
- Very large dimensions can use substantial memory and may fail depending on your device, browser, and available resources. A 30,720 px option does not guarantee every device can render that size.
- PNG is a raster format. It can become pixelated when zoomed beyond its actual resolution.
- SVGs that contain embedded low-resolution images or raster artwork cannot gain detail that is not present in the source.

## Technology

Built with HTML, CSS, and vanilla JavaScript. It uses browser SVG rendering, canvas pixel access, and the Compression Streams API to generate PNG files without a server-side conversion service.
