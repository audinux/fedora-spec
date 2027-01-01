# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-GRAVEDRIFT.webp

Name: fm1-GRAVEDRIFT
Version: 4.5.2
Release: 1%{?dist}
Summary: Play, and SEANCE remembers it, even if you weren't recording. HAUNT brings deleted notes back as ghosts. ANSWER replies to your phrases, MUTATE reshapes your rhythm. With Nola Drift's own voice, a bone flute, wine glasses, a blooming reverb and 64 patterns. Made from GHOULBOX by Jason Persinger.
License: GPL-3.0
URL: https://github.com/SammiBabe666/gravedrift
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/gravedrift-4.5.2.fwsc

%description
Play, and SEANCE remembers it, even if you weren't recording. HAUNT brings deleted notes back as ghosts. ANSWER replies to your phrases, MUTATE reshapes your rhythm. With Nola Drift's own voice, a bone flute, wine glasses, a blooming reverb and 64 patterns. Made from GHOULBOX by Jason Persinger.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 4.5.2-1
- update to Fri Jan 01 2027-1