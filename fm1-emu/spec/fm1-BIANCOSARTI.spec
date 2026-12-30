# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BIANCOSARTI.png

Name: fm1-BIANCOSARTI
Version: 0.5
Release: 1.beta%{?dist}
Summary: Eight classic keyboards: CP70, Rhodes, Wurlitzer, Pianet, Juno-106, B-3, Minimoog and Prophet-5, with an arpeggiator, effects and a hologram of each. And DECA-DANSE: a techno set that writes and mixes itself, while you work the knobs. Beta: not tested on a real FM-1 yet.
License: MPL-2.0
URL: https://github.com/gmpanzironi/biancosarti
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/biancosarti-0.5-beta.fwsc

%description
Eight classic keyboards: CP70, Rhodes, Wurlitzer, Pianet, Juno-106, B-3, Minimoog and Prophet-5, with an arpeggiator, effects and a hologram of each. And DECA-DANSE: a techno set that writes and mixes itself, while you work the knobs. Beta: not tested on a real FM-1 yet.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5-1.beta
- update to Wed Dec 30 2026-1