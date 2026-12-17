# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-Si_Zhu__SiZhu.webp

Name: fm1-Si_Zhu__SiZhu
Version: 0049
Release: 1%{?dist}
Summary: Play traditional Chinese instruments and ambient soundscapes on the FM-1. Shape guzheng tremolo, erhu bow pressure and dizi vibrato with knobs. The screen shows traditional instrument names and playing techniques in Simplified Chinese.
License: AGPL-3.0
URL: https://github.com/du-song/fm1-sizhu
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sizhu-0049.fwsc

%description
Play traditional Chinese instruments and ambient soundscapes on the FM-1. Shape guzheng tremolo, erhu bow pressure and dizi vibrato with knobs. The screen shows traditional instrument names and playing techniques in Simplified Chinese.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0049-1
- update to Thu Dec 17 2026-1