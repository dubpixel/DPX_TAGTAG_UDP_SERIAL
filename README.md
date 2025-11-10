<!-- Improved compatibility of back to top link: See: https://github.com/othneildrew/Best-README-Template/pull/73 -->
<a id="readme-top"></a>

<!--  *** Thanks for checking out the Best-README-Template. If you have a suggestion that would make this better, please fork the repo and create a pull request or simply open an issue with the tag "enhancement". Don't forget to give the project a star! Thanks again! Now go create something AMAZING! :D -->



<!-- /// d   u   b   p   i   x   e   l  ---  f   o   r   k   ////--v0.5.7 -->
<!--this has additionally been modifed by @dubpixel for hardware use -->
<!--search dpx_tagtag_udp_serial.. search & replace is COMMAND OPTION F -->

<!--this is the version for software -->
<!--todo ** add small product image thats not in a details tag -->
<!--todo ** new software product image? Remove it? -->
<!--igure out how to get the details tag to properly render in jekyll for gihub pages.-->



<!-- PROJECT SHIELDS -->
<!--
*** I'm using markdown "reference style" links for readability.
*** Reference links are enclosed in brackets [ ] instead of parentheses ( ).
*** See the bottom of this document for the declaration of the reference variables
*** for contributors-url, forks-url, etc. This is an optional, concise syntax you may use.
*** https://www.markdownguide.org/basic-syntax/#reference-style-links
***
-->
<div align="center">

[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]
[![MIT License][license-shield]][license-url]
[![LinkedIn][linkedin-shield]][linkedin-url]
</div>
<!-- PROJECT LOGO -->
<div align="center">
  <a href="https://github.com/dubpixel/dpx_tagtag_udp_serial">
    <img src="images/logo.png" alt="Logo" height="120">
  </a>
<h1 align="center">dpx_tagtag_udp_serial</h1>
<h3 align="center"><i>UDP-to-Serial Bridge Tool</i></h3>
  <p align="center">
    A lightweight, cross-platform Python tool that receives UDP packets, processes them, and forwards the data to a serial device. Includes watchword detection for alerts.
    <br />
     »  
     <a href="https://github.com/dubpixel/dpx_tagtag_udp_serial"><strong>Project Here!</strong></a>
     »  
     <br />
    <a href="https://github.com/dubpixel/dpx_tagtag_udp_serial/issues/new?labels=bug&template=bug-report---.md">Report Bug</a>
    ·
    <a href="https://github.com/dubpixel/dpx_tagtag_udp_serial/issues/new?labels=enhancement&template=feature-request---.md">Request Feature</a>
    </p>
</div>
   <br />
<!-- TABLE OF CONTENTS -->
<details>
  <summary><h3>Table of Contents</h3></summary>
<ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#built-with">Built With</a></li>
      </ul>
    </li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#prerequisites">Prerequisites</a></li>
        <li><a href="#installation">Installation</a></li>
      </ul>
    </li>
    <li><a href="#usage">Usage</a></li>    
    <li><a href="#reflection">Reflection</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
</ol>
</details>
<!-- ABOUT THE PROJECT -->
<details>
<summary><h3>About The Project</h3></summary>
The dpx_tagtag_udp_serial is a simple yet powerful UDP-to-Serial bridge tool designed for networking and serial debugging tasks. It listens for incoming UDP packets on a specified port and interface, processes the data by stripping null terminators and appending CRLF (\r\n), then forwards the result to a selected serial port. If no serial port is chosen, it echoes the data to the console instead.

Key features include:
- **Watchword Detection**: Triggers a visual alert (flashing red text) whenever the watchword "rubberchicken" is detected in incoming UDP data.
- **Cross-Platform**: Works on Windows, macOS, and Linux with minimal dependencies.
- **Flexible Operation**: Start/stop listening with SPACE, clear screen with 'c', quit anytime with 'q'.
- **Debugging Support**: Displays received packets, processed data, and status messages for easy troubleshooting.

This tool is ideal for bridging network communications to serial devices, such as in IoT projects, hardware debugging, or data logging scenarios.

*author(s): Joshua Fleitell - i@dubpixel.tv | AI-assisted development*
</br>
<h3>Images</h3>

### FRONT
![FRONT][product-front]
</details>
<p align="right">(<a href="#readme-top">back to top</a>)</p>

### Built With 
 
 * [![Python][Python.org]][Python-url] - Core language
 * [![PySerial][PySerial.io]][PySerial-url] - Serial communication library

<!--
 * [![KiCad][KiCad.org]][KiCad-url]
 * [![Fusion360][Fusion-360]][Autodesk-url]
 * [![FastLed][FastLed.io]][FastLed-url]
 * [![Fusion360][Fusion-360]][Autodesk-url]
 * [![Next][Next.js]][Next-url]
 * [![React][React.js]][React-url]
 * [![Vue][Vue.js]][Vue-url]
 * [![Angular][Angular.io]][Angular-url]
 * [![Svelte][Svelte.dev]][Svelte-url]
 * [![Laravel][Laravel.com]][Laravel-url]
 * [![Bootstrap][Bootstrap.com]][Bootstrap-url]
 * [![JQuery][JQuery.com]][JQuery-url]
 
-->
<p align="right">(<a href="#readme-top">back to top</a>)</p>
<!-- GETTING STARTED -->

## Getting Started

  ### Prerequisites
  - **Python 3.8+**: Download from [python.org](https://python.org). Ensure it's added to your PATH.
  - **PySerial**: Install via `pip install pyserial` for serial port support.
  - **Optional**: Disable firewall for UDP testing if needed.

  ### Installation

  1. Clone the repo:
     ```sh
     git clone https://github.com/dubpixel/dpx_tagtag_udp_serial.git
     ```
  2. Navigate to the project directory:
     ```sh
     cd dpx_tagtag_udp_serial
     ```
  3. Install dependencies:
     ```sh
     pip install -r requirements.txt
     ```
  4. Run the script:
     ```sh
     python src/dpx_tagtag_udp_serial.py
     ```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- USAGE EXAMPLES -->
## Usage

1. **Launch the Tool**:
   - Run `python src/dpx_tagtag_udp_serial.py`.
   - The tool displays an ASCII splash screen and prompts for configuration.

2. **Select Network Interface**:
   - Choose from the listed network interfaces (e.g., Wi-Fi, Ethernet).
   - The tool binds to all interfaces by default for reliability.

3. **Enter UDP Port**:
   - Default is 8976. Press Enter to use default or enter a custom port (1024-65535).

4. **Select Serial Port**:
   - Choose from available serial ports (e.g., COM1 on Windows).
   - Select "None (echo only)" to skip serial output and echo to console instead.

5. **Set Watchword**:
   - Default is "rubberchicken". Press Enter to use default or enter custom.

6. **Operation**:
   - The tool starts listening automatically.
   - **Controls**:
     - **SPACE**: Pause/resume listening.
     - **'c'**: Clear the console screen.
     - **'q'**: Quit the tool immediately.
   - Incoming UDP packets are displayed with raw data.
   - Data is processed (null stripped, CRLF added) and forwarded to serial or echoed.
   - If "rubberchicken" is in the data, a flashing red alert appears.

7. **Testing**:
   - Send UDP packets to the selected IP/port (e.g., from another machine: `echo -n "test\x00" | nc -u <IP> 8976`).
   - Use Wireshark to verify packets: Filter `ip.src == <sender_ip> and udp and udp.dstport == 8976`.
   - Watch console for "Received: ..." and processing messages.

_For troubleshooting, ensure no firewall blocks UDP and the interface is active._
<!-- REFLECTION -->
## Reflection

* What did we learn?
  - UDP socket binding and cross-platform interface detection.
  - Threading for concurrent listening and input handling.
  - Minimal dependency design for portability.
* What do we like/hate?
  - Like: Simple, effective, and debug-friendly with real-time output.
  - Hate: Occasional port binding issues on Windows; could use more error resilience.
* What would/could we do differently?
  - Add configurable baud rates, more watchwords, or GUI mode.
  <!-- ROADMAP -->
## Roadmap

- [ ] Add support for multiple watchwords.
- [ ] Implement logging to file.
- [ ] Add TCP support as an option.
- [ ] Improve interface selection with IP validation.

See the [open issues](https://github.com/dubpixel/dpx_tagtag_udp_serial/issues) for a full list of proposed features (and known issues).

<!-- CONTRIBUTING -->
## Contributing

_Contributions are what make the open source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**._

If you have a suggestion that would make this better, please fork the repo and create a pull request. You can also simply open an issue with the tag "enhancement".
Don't forget to give the project a star! Thanks again!

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Top contributors:
<a href="https://github.com/dubpixel/dpx_tagtag_udp_serial/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=dubpixel/dpx_tagtag_udp_serial" alt="contrib.rocks image" />
</a>

<!-- LICENSE -->
## License

  Distributed under the UNLICENSE License. See `LICENSE.txt` for more information.
<!-- CONTACT -->
## Contact

  ### Joshua Fleitell - i@dubpixel.tv

  Project Link: [https://github.com/dubpixel/dpx_tagtag_udp_serial](https://github.com/dubpixel/dpx_tagtag_udp_serial)

<!-- ACKNOWLEDGMENTS -->
## Acknowledgments

<!--
  * [ ]() - the best !
-->

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- MARKDOWN LINKS & IMAGES -->
<!-- https://www.markdownguide.org/basic-syntax/#reference-style-links -->
[contributors-shield]: https://img.shields.io/github/contributors/dubpixel/dpx_tagtag_udp_serial.svg?style=flat-square
[contributors-url]: https://github.com/dubpixel/dpx_tagtag_udp_serial/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/gdubpixel/dpx_tagtag_udp_serial.svg?style=flat-square
[forks-url]: https://github.com/dubpixel/dpx_tagtag_udp_serial/network/members
[stars-shield]: https://img.shields.io/github/stars/dubpixel/dpx_tagtag_udp_serial.svg?style=flat-square
[stars-url]: https://github.com/dubpixel/dpx_tagtag_udp_serial/stargazers
[issues-shield]: https://img.shields.io/github/issues/dubpixel/dpx_tagtag_udp_serial.svg?style=flat-square
[issues-url]: https://github.com/dubpixel/dpx_tagtag_udp_serial/issues
[license-shield]: https://img.shields.io/github/license/dubpixel/dpx_tagtag_udp_serial.svg?style=flat-square
[license-url]: https://github.com/dubpixel/dpx_tagtag_udp_serial/blob/main/LICENSE.txt
[linkedin-shield]: https://img.shields.io/badge/-LinkedIn-black.svg?style=flat-square&logo=linkedin&colorB=555
[linkedin-url]: https://linkedin.com/in/jfleitell
[product-front]: images/front.png
[product-rear]: images/rear.png
[product-front-rendering]: images/front_render.png
[product-rear-rendering]: images/rear_render.png
[product-pcbFront]: images/pcb_front.png
[product-pcbRear]: images/pcb_rear.png
[Python.org]: https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white
[Python-url]: https://python.org
[PySerial.io]: https://img.shields.io/badge/PySerial-3.5+-green?style=for-the-badge&logo=python&logoColor=white
[PySerial-url]: https://pyserial.readthedocs.io/ 
