# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Ghost_Beat.webp

Name: fm1-Ghost_Beat
Version: 0.03
Release: 1%{?dist}
Summary: A step sequencer for minimal and experimental music in which every step has its own chance. 64 instruments in 8 groups, each with its own grid from quarters over triplets and quintuplets to 32nds, and its own length. The LFO is a field of Perlin noise.
License: MIT
URL: https://github.com/ascorbin/ghost-beat
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ghostbeat-0.03.fwsc

%description
A step sequencer for minimal and experimental music in which every step has its own chance. 64 instruments in 8 groups, each with its own grid from quarters over triplets and quintuplets to 32nds, and its own length. The LFO is a field of Perlin noise.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.03-1
- update to Wed Dec 30 2026-1