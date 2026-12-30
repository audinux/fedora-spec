# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Yehnah.webp

Name: fm1-Yehnah
Version: 0.1.0
Release: 1%{?dist}
Summary: Six-track groovebox firmware with 25 synthesis engines, 800+ presets and no samples. Chord layouts you play with one thumb, a 64-step sequencer, idea generators, songs with arrangement, SWARM, TRACE and XYZ sound-morphing pads, a browser editor and emulator.
License: GPL-3.0
URL: https://github.com/Mello-D/yehnah
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/yehnah-0.1.0.fwsc

%description
Six-track groovebox firmware with 25 synthesis engines, 800+ presets and no samples. Chord layouts you play with one thumb, a 64-step sequencer, idea generators, songs with arrangement, SWARM, TRACE and XYZ sound-morphing pads, a browser editor and emulator.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.0-1
- update to Wed Dec 30 2026-1