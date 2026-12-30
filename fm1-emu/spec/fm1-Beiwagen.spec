# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Beiwagen.webp

Name: fm1-Beiwagen
Version: 0.2
Release: 1%{?dist}
Summary: A USB sidecar for the OP-1 Field: the OP-1 streams its four tape tracks to the FM-1, the FM-1 sends a chosen track back as the OP-1's USB input to record, and its keys play the OP-1 over USB-MIDI.
License: GPL-3.0
URL: https://github.com/DPangerl/beiwagen
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/beiwagen-0.2.fwsc

%description
A USB sidecar for the OP-1 Field: the OP-1 streams its four tape tracks to the FM-1, the FM-1 sends a chosen track back as the OP-1's USB input to record, and its keys play the OP-1 over USB-MIDI.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2-1
- update to Wed Dec 30 2026-1