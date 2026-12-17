# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-ALTER.webp

Name: fm1-ALTER
Version: 1.1
Release: 1%{?dist}
Summary: ALTER turns the FM-1 into a live euclidean groove machine for industrial techno: 3 rhythm circles, 8 percussive engines (now with WAVE wavetables), dice and CHAOS to redraw a scene, Turing loops, a mixer per circle, master filter, delay and reverb, 48 scenes and a companion page in the browser.
License: GPL-3.0
URL: https://github.com/Forban5929/Alter-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/alter-1.1.fwsc

%description
ALTER turns the FM-1 into a live euclidean groove machine for industrial techno: 3 rhythm circles, 8 percussive engines (now with WAVE wavetables), dice and CHAOS to redraw a scene, Turing loops, a mixer per circle, master filter, delay and reverb, 48 scenes and a companion page in the browser.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Thu Dec 17 2026-1