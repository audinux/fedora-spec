# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-Porchlight.webp

Name: fm1-Porchlight
Version: 0.5.3
Release: 1.rc1%{?dist}
Summary: A Midwest emo groovebox for the M-VAVE FM-1. Two guitars trade clean arpeggios and palm-muted chords over bass and drums. Play riffs and shape verses and choruses across 12 styles inspired by American Football, The Get Up Kids, Braid and more.
License: MIT
URL: https://github.com/andreashxc/porchlight
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/porchlight-0.5.3-rc1.fwsc

%description
A Midwest emo groovebox for the M-VAVE FM-1. Two guitars trade clean arpeggios and palm-muted chords over bass and drums. Play riffs and shape verses and choruses across 12 styles inspired by American Football, The Get Up Kids, Braid and more.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.3-1.rc1
- update to Mon Dec 21 2026-1