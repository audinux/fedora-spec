# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM-1_ZX.webp

Name: fm1-FM-1_ZX
Version: 1.3.0
Release: 1%{?dist}
Summary: A ZX Spectrum 48K emulator: play Spectrum games with the FM-1's keys and knobs; pausing keeps your place, also after power-off. Five freely licensed games are built in, and a tool packs your own. Beeper music and effects can play on the FM synth, and it installs and updates over USB from the hub.
License: GPL-3.0
URL: https://github.com/okulik/fm1-zx
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1zx-1.3.0.fwsc

%description
A ZX Spectrum 48K emulator: play Spectrum games with the FM-1's keys and knobs; pausing keeps your place, also after power-off. Five freely licensed games are built in, and a tool packs your own. Beeper music and effects can play on the FM synth, and it installs and updates over USB from the hub.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.0-1
- update to Wed Dec 30 2026-1