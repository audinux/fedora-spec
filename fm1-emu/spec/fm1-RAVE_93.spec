# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-RAVE_93.webp

Name: fm1-RAVE_93
Version: 1.2.0
Release: 1%{?dist}
Summary: Hybrid jungle, hardcore and rave synthesiser with 160 presets, atmospheric pads, analogue stabs, live synthesis, deep bass, a 128-step two-track sequencer and eight pattern slots.
License: GPL-3.0
URL: https://github.com/RossFader93/rave93
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rave93-1.2.0.fwsc

%description
Hybrid jungle, hardcore and rave synthesiser with 160 presets, atmospheric pads, analogue stabs, live synthesis, deep bass, a 128-step two-track sequencer and eight pattern slots.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.0-1
- update to Wed Dec 30 2026-1