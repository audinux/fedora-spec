# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-AMASS-20.webp

Name: fm1-AMASS-20
Version: 1.3
Release: 1%{?dist}
Summary: AMASS-20 brings an MS-20 inspired patchbay and 15 alternate synth engines to the FM-1. Browse 63 factory sounds by category or engine, preview the wiring and switch engines without losing your edits. Save up to 16 patches with their synth and cables.
License: MPL-2.0
URL: https://github.com/krachmaninoff/amass-20
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/amass20-1.3.fwsc

%description
AMASS-20 brings an MS-20 inspired patchbay and 15 alternate synth engines to the FM-1. Browse 63 factory sounds by category or engine, preview the wiring and switch engines without losing your edits. Save up to 16 patches with their synth and cables.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3-1
- update to Wed Dec 30 2026-1