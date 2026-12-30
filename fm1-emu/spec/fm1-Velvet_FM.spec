# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Velvet_FM.webp

Name: fm1-Velvet_FM
Version: 0.7.0
Release: 1.id557%{?dist}
Summary: A homage to David Lynch and Angelo Badalamenti: a dark FM synth and an ambient machine in one. SYNTH: one key, one note. AMBIENT: one key lights a chord that grows, swells and answers you. 21 sounds and 21 animated scenes, each with its own background sound. Hold HOME to switch.
License: GPL-3.0
URL: https://github.com/MarkkuHi/velvet-fm-private
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/velvetfm-0.7.0-id557.fwsc

%description
A homage to David Lynch and Angelo Badalamenti: a dark FM synth and an ambient machine in one. SYNTH: one key, one note. AMBIENT: one key lights a chord that grows, swells and answers you. 21 sounds and 21 animated scenes, each with its own background sound. Hold HOME to switch.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7.0-1.id557
- update to Wed Dec 30 2026-1