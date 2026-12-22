# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-BIANCOSARTI.png

Name: fm1-BIANCOSARTI
Version: 0.4
Release: 1.beta%{?dist}
Summary: Eight classic keyboards: CP70, Rhodes, Wurlitzer, Pianet and Juno-106 from recordings; B-3, Minimoog and Prophet-5 modelled. An arpeggiator for the synths, drive, tremolo or wah, chorus or phaser, delay, reverb, and a hologram of each. Beta: not tested on a real FM-1 yet.
License: MPL-2.0
URL: https://github.com/gmpanzironi/biancosarti
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/biancosarti-0.4-beta.fwsc

%description
Eight classic keyboards: CP70, Rhodes, Wurlitzer, Pianet and Juno-106 from recordings; B-3, Minimoog and Prophet-5 modelled. An arpeggiator for the synths, drive, tremolo or wah, chorus or phaser, delay, reverb, and a hologram of each. Beta: not tested on a real FM-1 yet.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 22 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4-1.beta
- update to Tue Dec 22 2026-1