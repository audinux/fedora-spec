# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-Velvet_FM.webp

Name: fm1-Velvet_FM
Version: 0.7.0
Release: 1.id557%{?dist}
Summary: A dark FM synth and an ambient machine in one. SYNTH: one key, one note, 21 six-operator sounds. AMBIENT: one key lights a chord that grows, swells and answers you. Every view on the screen has its own living background sound. Hold HOME to switch.
License: GPL-3.0
URL: https://github.com/MarkkuHi/velvet-fm-private
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/velvetfm-0.7.0-id557.fwsc

%description
A dark FM synth and an ambient machine in one. SYNTH: one key, one note, 21 six-operator sounds. AMBIENT: one key lights a chord that grows, swells and answers you. Every view on the screen has its own living background sound. Hold HOME to switch.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 28 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7.0-1.id557
- update to Mon Dec 28 2026-1