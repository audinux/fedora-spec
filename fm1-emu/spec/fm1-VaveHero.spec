# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-VaveHero.webp

Name: fm1-VaveHero
Version: 0.6.1
Release: 1%{?dist}
Summary: A rhythm game: notes come down a neon highway, you play them on the white keys, and a synthwave band plays along, every sound made on the FM-1. Fourteen songs from EASY to EXP, and you can swap any of them for your own MIDI file from your browser. FREE SOLO parts, and MIDI MODE for a DAW.
License: GPL-3.0
URL: https://github.com/joakimskurk/fm1vavehero
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/vavehero-0.6.1.fwsc

%description
A rhythm game: notes come down a neon highway, you play them on the white keys, and a synthwave band plays along, every sound made on the FM-1. Fourteen songs from EASY to EXP, and you can swap any of them for your own MIDI file from your browser. FREE SOLO parts, and MIDI MODE for a DAW.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.1-1
- update to Wed Dec 30 2026-1