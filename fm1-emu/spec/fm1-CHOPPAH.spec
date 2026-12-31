# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-CHOPPAH.webp

Name: fm1-CHOPPAH
Version: 2.1.2
Release: 1%{?dist}
Summary: A break-first performance instrument: chop breaks into 16 slices, split two across the bar and bend them with eleven pads. Layer loops and one-shots, play a six-engine mono bass, record a 128-bar session and route it all through six effects on four buses. Packs of your own breaks.
License: MPL-2.0
URL: https://github.com/profikid/fm1-break-choppah/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/choppah-2.1.2.fwsc

%description
A break-first performance instrument: chop breaks into 16 slices, split two across the bar and bend them with eleven pads. Layer loops and one-shots, play a six-engine mono bass, record a 128-bar session and route it all through six effects on four buses. Packs of your own breaks.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.2-1
- update to Thu Dec 31 2026-1