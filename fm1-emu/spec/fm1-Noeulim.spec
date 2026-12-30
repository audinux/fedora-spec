# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Noeulim.webp

Name: fm1-Noeulim
Version: 1.1
Release: 1%{?dist}
Summary: Six ink-wash landscapes make ambient music as they move. A wave breaks, snow lands or a bird calls, and the scene answers in notes. Choose a mood, shape the sound with two knobs, or play along on the keys in Korean and other scales.
License: GPL-3.0
URL: https://github.com/Uendeligh/noeulim-fm1-source
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/noeulim-1.1.fwsc

%description
Six ink-wash landscapes make ambient music as they move. A wave breaks, snow lands or a bird calls, and the scene answers in notes. Choose a mood, shape the sound with two knobs, or play along on the keys in Korean and other scales.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Wed Dec 30 2026-1