# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-WaveGraph_DJFM.webp

Name: fm1-WaveGraph_DJFM
Version: 0.2.0
Release: 1%{?dist}
Summary: Mix two stereo tracks from a powered FAT32 USB drive. Scratch, sync tempo and key, and chop vocals with Slicer. Use the FM-1 controls or connect a Bluetooth MIDI DJ controller for jog wheels, hot cues, and beat loops. Plays MP3, AAC, FLAC, WAV, and AIFF.
License: Apache-2.0 OR MIT
URL: https://github.com/fm1-rust/wavegraph
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/wavegraphfm1-0.2.0.fwsc

%description
Mix two stereo tracks from a powered FAT32 USB drive. Scratch, sync tempo and key, and chop vocals with Slicer. Use the FM-1 controls or connect a Bluetooth MIDI DJ controller for jog wheels, hot cues, and beat loops. Plays MP3, AAC, FLAC, WAV, and AIFF.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.0-1
- update to Wed Dec 30 2026-1