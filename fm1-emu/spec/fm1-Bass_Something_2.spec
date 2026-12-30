# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Bass_Something_2.webp

Name: fm1-Bass_Something_2
Version: 0.9.6
Release: 1%{?dist}
Summary: Five instruments modelled on classic gear: a Bass Station II style synth with arp and sequencer, Drumtraks-style drums (99 patterns, 99 songs), an RMI Electra-piano, a B-3 organ with Leslie, and an RE-201 echo, mixed on an Acoustic 850 style desk. Motion recording, RND Synth companion.
License: MPL-2.0
URL: https://github.com/imijes/bass-something-2
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/basssomething2-0.9.6.fwsc

%description
Five instruments modelled on classic gear: a Bass Station II style synth with arp and sequencer, Drumtraks-style drums (99 patterns, 99 songs), an RMI Electra-piano, a B-3 organ with Leslie, and an RE-201 echo, mixed on an Acoustic 850 style desk. Motion recording, RND Synth companion.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.6-1
- update to Wed Dec 30 2026-1