# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ThereWolf.webp

Name: fm1-ThereWolf
Version: 0.11.2
Release: 1%{?dist}
Summary: An air theremin. Tilt an Android phone like a wand, play with a bare hand over its camera, or hover over the FM-1's own keys. Solo over songs it writes in twelve genres, strum strings in the air, sing chords, or scan a face and play its shape. Sixteen voices, and a browser version to try first.
License: MPL-2.0
URL: https://github.com/BestChickCorea/ThereWolf
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/therewolf-0.11.2.fwsc

%description
An air theremin. Tilt an Android phone like a wand, play with a bare hand over its camera, or hover over the FM-1's own keys. Solo over songs it writes in twelve genres, strum strings in the air, sing chords, or scan a face and play its shape. Sixteen voices, and a browser version to try first.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.11.2-1
- update to Wed Dec 30 2026-1