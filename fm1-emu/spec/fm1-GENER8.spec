# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-GENER8.webp

Name: fm1-GENER8
Version: 0.1
Release: 1%{?dist}
Summary: Generative music where layout is the patch. Instruments float on a canvas; fields of colour play them, change their notes and colour their sound, and instruments set each other off with ripples. FM, subtractive, drone, pad and additive voices, 13 presets and 16 slots for your own patches.
License: MPL-2.0
URL: https://github.com/gcoulby/gener8-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/gener8-0.1.fwsc

%description
Generative music where layout is the patch. Instruments float on a canvas; fields of colour play them, change their notes and colour their sound, and instruments set each other off with ripples. FM, subtractive, drone, pad and additive voices, 13 presets and 16 slots for your own patches.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1
- update to Wed Dec 30 2026-1