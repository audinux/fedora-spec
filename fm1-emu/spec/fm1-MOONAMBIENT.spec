# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MOONAMBIENT.webp

Name: fm1-MOONAMBIENT
Version: 2.1.0
Release: 1%{?dist}
Summary: Generative Ambient & Drone groovebox firmware for M-VAVE FM-1 (FM-1_706) with 4 evolving tracks (Textures, Sub Drone, Lush Pads, Celestial Arps), 72 presets, 27-key CHOP remix, and 16-bar organic Auto-Mix.
License: GPL-3.0
URL: https://github.com/guilhermeprimata/moonambient
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/moonambient-2.1.0.fwsc

%description
Generative Ambient & Drone groovebox firmware for M-VAVE FM-1 (FM-1_706) with 4 evolving tracks (Textures, Sub Drone, Lush Pads, Celestial Arps), 72 presets, 27-key CHOP remix, and 16-bar organic Auto-Mix.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.0-1
- update to Wed Dec 30 2026-1