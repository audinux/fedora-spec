# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-Bass_Something_2.webp

Name: fm1-Bass_Something_2
Version: 0.9.5
Release: 1%{?dist}
Summary: A Bass Station II style mono synth with arp and sequencer, plus a Drumtraks-inspired drum machine, an RMI Electra-piano style electric piano, a Hammond B-3 style tonewheel organ with its Leslie, and an RE-201 style tape echo and spring reverb. Motion recorder, 128 patches and SysEx dumps.
License: MPL-2.0
URL: https://github.com/imijes/bass-something-2
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/basssomething2-0.9.5.fwsc

%description
A Bass Station II style mono synth with arp and sequencer, plus a Drumtraks-inspired drum machine, an RMI Electra-piano style electric piano, a Hammond B-3 style tonewheel organ with its Leslie, and an RE-201 style tape echo and spring reverb. Motion recorder, 128 patches and SysEx dumps.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.5-1
- update to Thu Dec 17 2026-1