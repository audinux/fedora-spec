# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-U0U.webp

Name: fm1-U0U
Version: 0.4
Release: 1%{?dist}
Summary: A drum machine for the FM-1: 16 steps, 11 synthesized drums, and a step FX engine on the master bus where each effect lands only on the steps you choose. Patterns chain into a song, and it follows your computer's MIDI clock over USB.
License: GPL-3.0
URL: https://github.com/youlisse/U0U
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/u0u-0.4.fwsc

%description
A drum machine for the FM-1: 16 steps, 11 synthesized drums, and a step FX engine on the master bus where each effect lands only on the steps you choose. Patterns chain into a song, and it follows your computer's MIDI clock over USB.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4-1
- update to Wed Dec 30 2026-1