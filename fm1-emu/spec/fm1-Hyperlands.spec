# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Hyperlands.webp

Name: fm1-Hyperlands
Version: 1.1.4
Release: 1%{?dist}
Summary: A four-track synth and sequencer for industrial, EBM, darkwave and synthpop. Start from one of 10 genre-inspired patterns, shape 200 sounds and 13 drum kits, add circuit bends, arrange full songs and play them live with mutes, fills and filter sweeps.
License: GPL-3.0
URL: https://github.com/brian-cervino/hyperlands
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/hyperlands-1.1.4.fwsc

%description
A four-track synth and sequencer for industrial, EBM, darkwave and synthpop. Start from one of 10 genre-inspired patterns, shape 200 sounds and 13 drum kits, add circuit bends, arrange full songs and play them live with mutes, fills and filter sweeps.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.4-1
- update to Wed Dec 30 2026-1