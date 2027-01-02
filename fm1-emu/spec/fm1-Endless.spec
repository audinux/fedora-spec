# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Endless.webp

Name: fm1-Endless
Version: 0.9
Release: 1.beta%{?dist}
Summary: Generative music firmware. The music is created as it plays and keeps evolving. Choose one of four scenes, shape the music with four knobs, and play along with six keyboard sounds, an arpeggiator and a looper.
License: GPL-3.0
URL: https://github.com/momo20261121/endless-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/endless-0.9-beta.fwsc

%description
Generative music firmware. The music is created as it plays and keeps evolving. Choose one of four scenes, shape the music with four knobs, and play along with six keyboard sounds, an arpeggiator and a looper.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 0.9-1.beta
- update to Sat Jan 02 2027-1