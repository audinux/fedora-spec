# Status: active
# Tag: Firmware, Groove, Devel
# Type: FM1
# Category: Synthesizer

Name: fm1-Felucca
Version: 1.8.6
Release: 1%{?dist}
Summary: The custom firmware the others build on: the FM-1's own synth engines, a sequencer, effects and a better panel, with an editor in the browser.
License: GPL-3.0
URL: https://github.com/hugelton/Felucca/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/felucca-1.8.6.fwsc

%description
The custom firmware the others build on: the FM-1's own synth engines, a sequencer, effects and a better panel, with an editor in the browser.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 22 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.6-1
- update to Tue Dec 22 2026-1