# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-KRIECHSTROM.webp

Name: fm1-KRIECHSTROM
Version: 0.6
Release: 1%{?dist}
Summary: Dark industrial and EBM on the FM-1. Six drum kits of its own, feedback that howls in tune, a sidechain pedal that pumps, crushes or talks through a vocoder, strings that ring with the mix, tape cut and glued back wrong, the GLCH engine, 185 sounds. Says its screen aloud.
License: GPL-3.0
URL: https://github.com/Xforsa/kriechstrom/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/kriechstrom-0.6.fwsc

%description
Dark industrial and EBM on the FM-1. Six drum kits of its own, feedback that howls in tune, a sidechain pedal that pumps, crushes or talks through a vocoder, strings that ring with the mix, tape cut and glued back wrong, the GLCH engine, 185 sounds. Says its screen aloud.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6-1
- update to Wed Dec 30 2026-1