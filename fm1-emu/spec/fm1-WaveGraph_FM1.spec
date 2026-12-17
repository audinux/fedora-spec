# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-WaveGraph_FM1.webp

Name: fm1-WaveGraph_FM1
Version: 0.2.0
Release: 1%{?dist}
Summary: Make four-channel acid tracks with 303 bass synths, 808 and 909 drum machines, and many more instruments. Program patterns, record notes and mix each channel through its own effects.
License: Apache-2.0 OR MIT
URL: https://github.com/fm1-rust/wavegraph
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/wavegraphfm1-0.2.0.fwsc

%description
Make four-channel acid tracks with 303 bass synths, 808 and 909 drum machines, and many more instruments. Program patterns, record notes and mix each channel through its own effects.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.0-1
- update to Thu Dec 17 2026-1