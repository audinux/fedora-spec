# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-Simurgh.webp

Name: fm1-Simurgh
Version: 1.0.0
Release: 1%{?dist}
Summary: Indoor use only. Play thirty recorded bird calls across seven valleys. Pick a flock of up to six birds and shape how often they sing, how far away they sound and how they answer one another. Weave a drone through wind and water. Let a train pass and listen for who comes back.
License: AGPL-3.0
URL: https://github.com/du-song/fm1-simurgh
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/simurgh-1.0.0.fwsc

%description
Indoor use only. Play thirty recorded bird calls across seven valleys. Pick a flock of up to six birds and shape how often they sing, how far away they sound and how they answer one another. Weave a drone through wind and water. Let a train pass and listen for who comes back.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sun Dec 20 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Sun Dec 20 2026-1