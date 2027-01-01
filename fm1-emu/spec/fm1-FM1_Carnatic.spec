# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM1_Carnatic.webp

Name: fm1-FM1_Carnatic
Version: 2.0.0
Release: 1%{?dist}
Summary: A generative Carnatic concert and practice synth: whole concerts with mridangam, violin and tanpura, lessons and a song recorder. 154 ragas, 42 varnams, 18 lead voices, 7 talas. All sound is synthesized.
License: GPL-3.0
URL: https://github.com/cindulasai/fm1-carnatic
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1carnatic-2.0.0.fwsc

%description
A generative Carnatic concert and practice synth: whole concerts with mridangam, violin and tanpura, lessons and a song recorder. 154 ragas, 42 varnams, 18 lead voices, 7 talas. All sound is synthesized.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 2.0.0-1
- update to Fri Jan 01 2027-1